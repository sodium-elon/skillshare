# Confident-garble recovery: the Dolly Parton / "Bill McCartney" case

## The bug

John's father listened to Dolly Parton. Whisper transcribed "play a song by
Bill McCartney" at ~10/10 STT confidence. The pipeline just asked him to repeat.

Three stacked causes, each independently enough to block recovery:

1. `_repair_artist` (the existing DB/vocab repair path) is gated on
   `confidence < STT_REPAIR_CONFIDENCE_FLOOR` (0.5). High-confidence garble
   never enters it — returns the text untouched.
2. Even when it runs, `_repair_candidates` gives the listening vocabulary a
   `limit-4` quota (8/12 seats) consumed in FILE ORDER from
   artist-vocabulary.txt. Dolly is line 18 → starved out of the candidate pool.
3. Exact catalog resolve on the misheard name ("Bill McCartney") misses →
   `execute()` returns `music.CLARIFY`. "Just asked again."

## Root cause of each

- The confident-garble gap: confidence is a measure of acoustic piety, not
  correctness. A confidently-spoken wrong name is a repair target exactly like
  a low-confidence one, but the low-confidence gate excludes it.
- `_repair_candidates` vocab budget: `vocab_budget = max(0, limit - 4)`,
  looped over `_load_artist_vocabulary()` in file order, `break` once budget
  filled. Entry 18 (Dolly) was never reached.
- Popularity ordering: `artist_names` has 8,307 rows tying at popularity=1000.
  `order by popularity desc, fame desc` ranks Dolly (fame=4) ~565th, so any
  bounded top-N (`_top_artist_hotwords`) cannot surface her. Global popularity
  is NOT a working recovery key for a specific famous-but-common artist.

## The fix

New `music._artist_db_fallback(artist, confidence)` on the missed single-artist
resolve, wired BEFORE `music.CLARIFY` in `execute()` (artist branch):

```python
elif op == 'artist':
    lookup = 'itunes_exact_artist'
    result = music._resolve_artist(intent, artist)
    if not result:
        lookup = 'db_vocab_artist_fallback'
        result = music._artist_db_fallback(artist, confidence)
```

Fallback logic:
- Require `confidence >= STT_REPAIR_CONFIDENCE_FLOOR` else return None (a
  clearly-low-confidence utterance should still ask for a repeat).
- Build candidates = FULL listening vocabulary (all entries, NO file-order
  quota → Dolly always present) + DuckDB/Postgres phonetic anchors + optional
  catalog gap-fill. Cap pool at ~24, dedupe, drop the literal suspect.
- Let Jev pick via `_jev_select_artist` (no-match option). Only if Jev chooses
  a real artist at `conf >= STT_REPAIR_MIN_CHOICE_CONFIDENCE` does it re-resolve
  that artist against the live catalog and emit a command.
- `except TypeSafeUnavailable: return None` (fail safe to clarify — do NOT
  re-raise). A best-effort recovery that cannot distinguish garble from an
  unknown artist must degrade to asking again, never to a wrong guess and never
  to an unhelpful "TypeSafe unavailable" error in place of a cleanup.

## Seam test (the RED → GREEN pattern)

`tests/test_music.py::test_garbled_artist_resolve_falls_back_to_db_before_clarifying`

Stubs `music._artist_db_fallback(artist, confidence)` to return the Dolly
command dict, routes `{operation: artist, artist: "Bill McCartney", confidence:
0.95}`, mocks `_catalog` to `[]`, then asserts the request resolves to
"Play songs by Dolly Parton on Apple Music" — proving the artist branch reaches
the fallback before CLARIFY. A companion test
(`test_artist_not_in_catalog_prompts_clarification`, "Nobody Real") asserts a
genuinely-unknown artist still clarifies; it passes because the real fallback
returns None under Jev-unavailable / no-match.

Verification: `pytest -q -o 'addopts=' tests/` → 299 passed (incl. both tests),
plus `py_compile` on the two changed files.

## Takeaways for future sessions

- "It just asked to repeat" on a high-confidence transcript is an
  artist-recognition failure with a DETERMINISTIC fix pattern, not a
  mic/wake-timing problem. Check the confident-garble gap first.
- When one resolution path ("exact catalog") fails, the second path must exist
  and be reachable for high-confidence input, and its pool must not recreate
  the same starvation.
- Best-effort recovery = fail-safe to clarification; only emit a command under
  Jev confidence AND a live catalog resolve. Never fabricate a substitution.