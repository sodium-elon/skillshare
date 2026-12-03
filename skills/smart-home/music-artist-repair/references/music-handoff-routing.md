# music_handoff — implemented recorded-voice routing seam (2026-09-26)

The current recorded post-wake voice turn routes through a dedicated module,
`plugins/voice_stack/music_handoff.py`, NOT the legacy `_jev_music_gate`
2-tuple gate. This supersedes the older text-only description in the SKILL.md
body. The router decodes the post-chime request, then hands the ORIGINAL WAV
plus verbatim transcript evidence to DJ Yakkuza on a music verdict; DJ owns
interpretation, further DB research and playback.

## Layered decision (exactly as built)

`decide(hypotheses)` returns `{'route','probability','hypotheses','artist_hints'}`:

- `judge_music(state)` → one TypeSafe Noul (jev-latest): `P(music)`.
- `p >= 0.8`  → route `music`    (forward to DJ, NO DB lookup)
- `p <= 0.2`  → route `nonmusic` (HA/general handling, no DB lookup)
- ambiguous (between thresholds) → `collect_artist_hints(records)`, then
  re-`judge_music` with hints present:
  - `p >= 0.5` → `music`
  - `p <= 0.2` → `nonmusic`
  - else       → `uncertain` → ask user to repeat (safe clarification)

Thresholds `CONFIDENT_MUSIC=0.8 / CONFIDENT_NONMUSIC=0.2 / ROUTE_MUSIC=0.5`
are PROVISIONAL engineering defaults for shadow deployment — documented as
uncalibrated, not optimized. Re-tune from live outcomes.

## The governing principle: domain confidence ≠ identity confidence

Jev answers ONE question on the recorded path: "is this a music-domain
request?" It does NOT pick an artist, song, playback-vs-discussion, or command.
Strong music-domain evidence can exist even when the ARTIST is garbled
("Face the beaters" still reads as music to route to DJ). Do not gate routing
on resolving the exact artist first, and do not treat a low
"did-I-name-the-artist" signal as proof the domain is not music. Candidates are
HINTS (provenance + candidate strings), never identity assertions — a fuzzy
DB match is retrieval suggestion, not confirmation the speaker named them.

## Pitfalls that the tests now lock in

- **Preserve pass one.** A failed or worse second decode must NOT erase a good
  first transcript. `build_prompt` includes all hypotheses with provenance
  (`initial_stt`, `same_wav_medium_stt`); "Play the Beatles" survives even if
  the re-listen garbles it. Re-listening is OPTIONAL for DJ, not mandatory.
- **Ambiguous-only DB.** The DB is consulted ONLY in the uncertain band —
  never on confident music or confident nonmusic. Bounded: max 6 spans × 5
  candidates, DuckDB then Postgres fallback, DB outage → `[]` within budget
  (no playback triggered by absence of a lookup).
- **Fail closed on outage.** Jev unavailable / missing key / invalid probability
  (NaN, inf, out-of-range, wrong type) → `music.UNAVAILABLE`; never raw playback.
- **Nonmusic can't re-enter the legacy music path.** The recorded route sets
  `_music_decided=True` and dead-ends `_collect_music_evidence` /
  `_resolve_music_request` / `_alexa_playback_return` for the post-HA fallthrough,
  so TV/podcast/news requests can't leak into music.
- **Provenance sanitization.** Jev telemetry emits model + probability only —
  never transcript text or API key.

## Test seam migration (old → new)

Existing `test_plugin.py` lifecycle mocks used `_jev_music_gate` returning
`(bool, bool)`. They now monkeypatch `music_handoff.judge_music` to return a
float (e.g. `0.9` music / `0.1` nonmusic), or raise
`music.TypeSafeUnavailable` for the outage case. New hermetic coverage:
`tests/test_music_handoff.py` (module) and `tests/test_recorded_routing.py`
(routing seam, incl. preserve-pass-one + outage + uncertain-never-reaches-DJ).
Run `pytest -q -o 'addopts=' tests/` — full suite green.

## Subagent completion pitfall

When a delegated subagent writes files, VERIFY the file is complete before
trusting it: this session the `music_handoff.py` from a fan-out batch was hit
by an OpenRouter 429 mid-write and shipped only `judge_music` +
`collect_artist_hints` — `decide` / `build_prompt` were MISSING while the batch
reported "completed". A completed status is a self-report; stat/re-read the
artifact and check every expected symbol exists.