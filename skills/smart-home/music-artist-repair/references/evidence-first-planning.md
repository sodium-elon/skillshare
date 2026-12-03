# Evidence-first planning: retained-audio repair

## Trigger

Use this path when a music-shaped utterance has low STT confidence or conflicting hypotheses. Do not repair one slot, rewrite the sentence, and then classify the rewritten text.

## Failure signature that exposed the architecture bug

A retained recording intended as a two-artist request produced a pass-1 transcript resembling `Play that song by Toe-to-Doo-Doo-Doo` at ~0.30 confidence. The old flow:

1. reduced the problem to one garbled artist slot;
2. sent a flat candidate Choice to Jev;
3. accepted a plausible lower-ranked phonetic match;
4. rewrote the transcript as a clean one-artist request;
5. interpreted `that song` as a research clue;
6. selected a famous catalog result for the wrong artist.

The safety failure was not DuckDB retrieval: the intended artists were already available. It was premature mutation and loss of whole-request uncertainty.

## Correct flow

```text
retained WAV
  -> pass-1 transcript/confidence (immutable)
  -> one generic music-domain re-listen of the SAME WAV
     (no artist hotwords; preserve all names and relation words)
  -> evidence[] = [{text, confidence, source}, ...]
  -> extract all candidate-search slots across all hypotheses
  -> independent DuckDB search per slot with a reserved quota
  -> merge/dedupe DB candidates, then fill remaining seats with owner prior
  -> one typed Jev plan over all evidence + candidate provenance
  -> local validation of kind, completeness, primary, secondary, and every confidence
  -> catalog canonicalization only after a complete validated plan
  -> dry-run dispatch or clarification
```

## Hard invariants

- Preserve the original transcript; never hand downstream a repaired sentence as if STT produced it.
- Re-listen is evidence generation, not an oracle.
- The re-listen prompt is domain-level and artist-agnostic.
- Every detected artist slot gets an independent DuckDB quota. The first slot and owner vocabulary cannot starve later slots.
- Candidate provenance (`artist_database`, `owner_prior`) and rank are sent to Jev.
- Jev produces one bounded plan: request kind, primary artist, optional secondary artist, and completeness.
- Validate request-kind confidence and every required artist confidence at the dispatch boundary.
- A trailing `and`, `with`, `featuring`, `feat`, or `ft` with no second name is incomplete evidence.
- Duplicate primary/secondary selections are invalid.
- `that song` / `the song` is an anaphor, not a title. Never query the catalog and select its first result for it.
- Descriptive clues such as `that song from Titanic` or `that song where they say ...` are not bare anaphors and may follow the bounded clue-selection path.
- Ask-back is fail-closed behavior, but it is still a failed dry test if the user's intended request was not resolved. Report it plainly.

## Dynamic candidate budgeting

For evidence planning, do not reuse a combined pool where vocabulary leads and only four DB seats remain. Given `N` extracted slots and a total limit `L`:

1. compute a per-slot quota of at least two (`max(2, L // N)`);
2. query the DuckDB read replica separately for every slot;
3. use Postgres only if DuckDB returns nothing for that slot;
4. add up to the quota from each slot, deduping canonical names;
5. fill remaining seats from owner prior.

This was validated with arbitrary names: the first hypothesis misspelled both names, the generic re-listen improved them, DuckDB returned both independently, and Jev produced a complete two-artist plan with all decision confidences above the dispatch floor.

## Re-decode prompt shape

Use wording equivalent to:

> This is a spoken music playback request. Transcribe the complete request faithfully. Preserve every named performer and relationship word such as and, with, featuring, or feat. Do not infer missing words.

Do not inject candidate names. A broad 100+ artist hotword list worsened a retained recording. A tiny list containing the known answer can rescue a lab replay, but that is hindsight and not a production solution.

## Required regression matrix

- Callback receives `audio_path` and a bounded `redecode` callable while the WAV exists.
- WAV cleanup/retention occurs after routing.
- An internal callback `TypeError` invokes the callback once; it is not mistaken for an old callback signature.
- Regex-recognized and Jev-gate-recognized music requests use the same evidence collector.
- High-confidence/non-music requests do not pay re-decode latency.
- Incomplete relationship evidence cannot call Jev planning or the catalog.
- Arbitrary two-artist evidence uses balanced per-slot DB candidates and one planning call.
- Weak request-kind confidence cannot dispatch even if artist choices are strong.
- Bare anaphoric song requests never call the catalog.
- Named titles and descriptive clues remain functional.
- Retained failure replay cannot reproduce the prior wrong command.
- Full test suite passes before byte-identical deployment.

## Verification reporting

Present the tape first: raw pass 1, generic re-listen, confidences, candidate source summary, plan fields/confidences, final action. Then give an unvarnished verdict:

- correct dry-run command = pass;
- wrong command = fail;
- clarification/ask-back when the user expected resolution = safe failure, not success;
- no resolver event because STT discarded = capture/STT failure.