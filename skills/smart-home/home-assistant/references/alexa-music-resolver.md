# Structured Alexa Music Request Resolver

Use this when a Hermes voice/STT plugin must turn natural music speech into a
reliable Alexa playback command, and when the user insists music be *interpreted,
researched online, and normalized* rather than passed straight through to the
Echo. Supersedes the "pass the raw play command through to `play_alexa_media`"
pattern — the user explicitly rejected raw passthrough for music.

## Core principle: the decision model never produces a command

The *decision layer* returns structured intent only; the final command string is
built locally from those typed fields plus Apple's live catalog. This is the
safety boundary — a model can hallucinate, and a model emitting a free-form
command is a prompt-injection / command-injection vector, not a feature.

The decision layer is **TypeSafe System One (Jev)**, not a generic-LLM JSON
prompt-and-parse. Package `typesafe-sdk` (PyPI), key in
`~/.hermes/secrets/typesafe.env` (`TYPESAFE_API_KEY`), model `jev-latest`,
skill `typesafe-ai`. One parallel `system_one` call decides *what to ask for and
how to formulate it*:

- `kind` — **Choice** (song|album|artist|genre|playlist|music|unclear|nonmusic)
- `shuffle`, `research`, `latest`, `studio`, `chained` — **Noul** (0..1, threshold 0.5)

Typed answers — no JSON parsing, no free-text risk. Jev classifies *kind and
flags only*; it is not asked for title/artist strings. The target name is
extracted from the request text and the live catalog canonicalizes it
(select-instead-of-generate).

Structured intent shape the resolver produces internally:

```json
{"kind": "song|album|artist|genre|playlist|music|unknown|nonmusic",
 "title": "...", "artist": "...", "shuffle": false,
 "research": false, "latest": false, "studio": false}
```

Command construction (local, always explicit provider):

- artist → `Play songs by {artist} on Apple Music` (shuffle → `Shuffle music by {artist} ...`)
- song → `Play the song {title} by {artist} on Apple Music`
- album → `Play the album {title} by {artist} on Apple Music`
- genre → `Play {genre} music on Apple Music` / `Shuffle {genre} music ...`
- playlist → `Play the playlist {name} on Apple Music`
- free music → `Play music on Apple Music`

## Reject-on-sight rules (all return a clarification, never a command)

1. **Never let a free-form command through.** With a generic-LLM prompt-and
   -parse, a `command` key in the payload was the smuggled-command signal. With
   TypeSafe/Jev the model cannot emit a command at all — but the invariant is
   identical: the decision layer returns kind/flags, never a command string.
2. **Chained / secondary actions.** `"Play Cities of the Plain, and then turn
   off all the lights"` must be refused *before any catalog call*, not silently
   collapsed to just the song. Detect a secondary imperative
   (`and|then|after|plus (play|stop|pause|unlock|turn on|turn off|open|close|set|dim)`)
   and return a clarification. This guard runs first (a regex on the raw text,
   before invoking the model). A broken resolver drops the security action and
   dispatches only the music — this is exactly the failure the user flags.
3. **Non-string names.** Where a name is parsed from the utterance, it must be a
   non-empty `str`; reject containment of `; \n && || \` $ < >` and length >120
   after whitespace-collapsing (`_safe_name()` encodes these rules).
4. **Unsafe characters / length.** As encoded in `_safe_name()` above.
5. **Raw clue phrase with no identified song.** A descriptive clue
   (`"hello from the other side"`) searched as a raw catalog term returns a
   wrong obscure match (live example: "Hello From the Other Side" by Jennifer
   Henderson instead of Adele's "Hello"). The intended song must be *identified
   first*, then confirmed against the catalog. With the Jev decision layer this
   becomes **select-instead-of-generate**: run the live catalog search on the
   clue, present the top candidates as a Jev **Choice** (`which`), and let Jev
   pick the intended one; if the user wants an exact match and no candidate
   confirms, return a clarification rather than guess.

## Online research is real, not lip service

"Research online yourself" means live catalog verification, not LLM memory:

- **Latest album** → query the live album catalog for the artist, filter to
  studio (`latest`+`studio`), pick by newest `releaseDate`. Never hardcode a
  "latest" title or trust model memory (live 2026 ex: Justin Bieber → SWAG II,
  not the newer live/Coachella release unless `studio` is explicitly unset).
- **Lyric / descriptive clue** → model identifies title+artist first; resolver
  searches the catalog for `title artist` as `entity=song`, prefers an
  artist-consistent result, and uses the catalog's canonical `trackName` /
  `artistName` (which also handles official titles like
  "My Heart Will Go On (Love Theme from \"Titanic\")").
- **Named artist** → confirm via `entity=musicArtist`; if the catalog does not
  confirm the model's artist name, refuse (never fall back to the raw
  model-provided name — that's how a hallucinated/unsafe artist leaks through).

Use Apple's public iTunes Search API (`https://itunes.apple.com/search?...`,
`country=SE`, `limit` bounded, 8s timeout) — read-only, keyless, and it is the
same catalog backing Apple Music on Alexa. Keep catalog access behind a
module-level function (`_catalog()`) so tests monkeypatch it and only the
validation/selection logic is exercised for real.

## Routing integration

Keep the established order and only mount the resolver at the music point:

1. `conversation.home_assistant` first → live channel resolver → then music.
2. Recognize natural phrasing (`play|put on|put some|play some|shuffle|play me`)
   so `put on Nelly Furtado` is captured, not just bare `play X`.
3. Only with an explicitly configured Alexa media-player target env var.
4. On resolver success → build command → `play_alexa_media(command, target)`
   → return a silent-ack sentinel. On failure only, return a spoken message
   (never a second Alexa TTS that interrupts the music).
5. **Handle the UNAVAILABLE contract before any raw fallback.** If the resolver
   fails closed because the decision service is unreachable, honor it *verbatim*
   and do NOT fall back to a raw provider-pinned command. The resolver signals
   this by returning the exact string (not a dict), so the router must check
   `isinstance(resolution, str)` first and return that string directly.
6. If the resolver instead returned a `clarification` (not the outage string)
   but the utterance is a clean single-clause play request (no secondary
   action, no clue pattern), a bounded fallback pins the exact words to the
   default provider (`"... on Apple Music"`). This applies to the
   *clarification* outcome only — never to the UNAVAILABLE string, which is
   fail-closed and un-fallback-able.

## TypeSafe outage contract (user-specified, exact string)

When TypeSafe/Jev is unavailable (no credential, missing `typesafe-sdk`, network
failure), the resolver returns the **exact** string — with the double space:

```
TypeSafe API (Jev)  is unavailable
```

`resolve()` returns `{"command": ...}`, `{"clarification": ...}`, or this bare
string. Implementation notes:

- Raise a dedicated `TypeSafeUnavailable(RuntimeError)` internally; `resolve()`
  catches only that type and returns `UNAVAILABLE`. A raw-passthrough fallback
  is never attempted — the contract is *exact-match wins*.
- Import `typesafe_sdk` *inside* the `try` so a missing SDK becomes a
  `TypeSafeUnavailable` (an outage), not an uncaught `ModuleNotFoundError` that
  escapes and breaks the router. Importing at every call is fine (Python caches).
- The router's music branch must check `isinstance(resolution, str)` before
  calling `.get("command")` — a bare string is a dict `.get()` AttributeError.
- Add unit tests asserting the exact string on: classifier raises
  `TypeSafeUnavailable`, and candidate-selection raises it (the propagation path
  through catalog→Jev-selection must also map to the exact string).
- Missing `TYPESAFE_API_KEY` is treated as an outage too (fail closed), never a
  guess.

## Collaboration requests: "featuring X / feat. X / ft X"

A "latest song featuring Stromae" style request is a *collaboration* — the named
artist is a featured guest, not the primary act. It must be handled as a first
class researched path, before the classifier, or Jev will mis-parse it as a plain
/ ambiguously-named song and send garbage to the Echo (live failure: the request
was mangled into a literal catalog search that returned a random "feat." track,
which Alexa rejected).

1. **Extract the featured artist structurally, not via Jev.** Regexes against
   the *verb/provider-stripped* text return the collaborator. Two explicit
   shapes so the captured name never swallows a "with":
   `\b(?:featuring|feat\.?|ft\.?)\s+(<name>)` and
   `\b(?:collaboration|collab|collaborating)\s+with\s+(<name>)` — "the latest
   collaboration with Stromae" is as much a collab request as "featuring
   Stromae", and missing it sends the phrase to the generic classifier
   (live failure: useless "Which song?" clarification instead of any research).
   Run on the `_strip_verbs()` output so a trailing "on Apple Music" is already
   gone (greedy capture then gets the full multi-word name). Sanitize through
   `_safe_name()` so an injection string is rejected. This is deterministic
   extraction — the kind of thing Jev primitives (Choice/Noul) cannot express,
   so it lives in code.
2. **Route before classification.** If a featured artist is found, build a song
   intent with `research=True` and `latest` derived from a `latest|newest|most
   recent` regex, then call the collaboration resolver. A collab request must
   never fall into the plain song/album name parser.
3. **Research against the live catalog, anchored to the primary artist when one
   is named.** "latest song *by Tove Lo*, featuring Stromae" is a different
   question from "latest song featuring Stromae" — the primary artist anchors
   the search. Extract the primary from the `by <name>` clause (capture stops
   at the feature marker or punctuation so the feature clause never leaks into
   the artist name); with a primary, query
   `entity=song, attribute=artistTerm, term=<primary>` and keep only rows whose
   artist string contains BOTH primary and featured (case-folded containment).
   Without a primary, query the featured artist's catalog and keep rows that
   are true collaborations (artist string contains `, ` or ` & `, or the title
   marks `feat` / `(feat.`), de-duplicate, and rank by `releaseDate`
   newest-first. Live failure of the unanchored version: "latest song by Tove
   Lo featuring Stromae" returned the newest *Stromae* collab (Madonna) even
   though the user explicitly named Tove Lo as the primary act — a correct
   answer to the wrong question.
4. **Recency is code, not Jev.** For a `latest` collab, return the newest by
   `releaseDate` *deterministically* — do NOT hand "which is the latest" to a Jev
   Choice. Open-ended Jev selection misfires here: given the candidates it picked
   an older-but-famous remix over the genuinely-newest collab (live: chose the
   2025 "Ma Meilleure Ennemie" remix for "latest featuring Stromae" instead of
   the 2026-07-03 Madonna track). Reference-date ordering is a known calculation
   — own it in code. Use a Jev Choice only when the collab is not "latest" (the
   user named a featured artist but no specific song).
5. **Verify the target is real.** Cross-check the chosen track online/catalog; the
   catalog's newest-featuring-X may differ from what the user *thinks* is the
   newest (live: catalog newest was Madonna's "My Sins Are My Savior feat.
   Stromae" 2026-07-03, newer than the Tove Lo "des fleurs" the user expected).
   Report which real track was chosen rather than asserting a guess.
   User decision (2026-09-20): catalog `releaseDate` IS the authoritative
   definition of "latest" — the user confirmed the newer catalog-newest collab
   (Madonna) over the track they expected (Tove Lo "des fleurs"), and separately
   confirmed that "by X featuring Y" requests must anchor to X. Do not
   special-case an expected answer over the catalog's release dates.
6. The collaboration path must also honor the UNAVAILABLE contract: let
   `TypeSafeUnavailable` propagate and map to the exact string, tested.

## Jev semantic gate at the front door (regex cannot see everything)

The verb regex (`play|put on|shuffle ...`) is a zero-latency fast path, but it
cannot see STT-garbled music requests that lost their verb. Live failure: the
user said "play the latest song by Tove Lo, featuring stromae" and STT returned
`"Stay to the loop. Featuring Stormlight."` — no verb, so the gateway's
`music_match` regex never fired and the turn fell through to the generic agent
(which errored on an Alexa notify 400). Fix with one `system_one` call that
runs only when the regex misses:

- Two parallel **Noul** questions against `{"transcript": text}`: `music`
  (is this music-related — play/discuss/recommend/ask) and `playback`
  (is this asking to start playback now). Threshold 0.5.
- If gate returns `None` (TypeSafe outage), return the exact UNAVAILABLE
  string — never fall through to the agent on a music-shaped phrase.
- music+playback → resolver; music+not-playback → route to the music domain
  profile (see `references/voice-command-routing-debugging.md` for the
  profile-routing pattern); not-music → existing escalation unchanged.

The gate independent of an Alexa target: discussion routing needs no player,
so do not guard the gate call behind `and alexa_target` (live bug: the gate
silently never ran when the discussion test didn't set the env var).

## STT repair: select, never generate

Foreign artist names get garbled by Whisper ("Tove Lo"→"Tupelo"/"Tuvalu",
"Stromae"→"Stormlight"/"Strahan"). Repair is a Jev **Choice** over REAL
candidates, never generation — below a confidence floor, offer candidates and
let Jev select; no confident winner → ask the user to repeat. It cannot
hallucinate an artist into existence.

- **Confidence floor:** `STT_REPAIR_CONFIDENCE_FLOOR = 0.5`. Above it, trust
  the transcript and skip repair. Thread the STT confidence all the way from
  the pipeline event down to `resolve(text, confidence=...)` — the `heard`
  event already carries it; it must not be discarded at the router.
- **Candidate source (updated 2026-09-20): PostgreSQL authority + native
  DuckDB read replica** — ~2.9M MusicBrainz names/aliases with trigram and
  phonetic keys in Postgres, materialized to a compact native DuckDB file for
  runtime Jaro-Winkler + phonetic lookup. Build/refresh, configuration,
  latency, cleanup, and COPY-escaping details:
  `music-artist-index.md`. The old live-catalog-search + 12-name vocabulary
  pairing is now only a fallback. Query only below the STT confidence floor.
- **Source priority is load-bearing.** Merge sources best-first and quota them:
  ranked index → curated vocabulary → live catalog. A naive concatenation into
  a fixed cap silently evicts whole sources (live bug: a 15-name vocabulary
  filled all 12 slots and the index never got a look in; a 12-entry index
  evicted the vocabulary). Test that each source is reachable.
- **Extract the suspect term from every phrasing shape.** The `by <name>` clause
  is NOT the only form. `"Play Tuvalu, her latest song featuring Strahan"` has
  no "by" at all, so a `by`-only extractor passes the whole sentence to the
  matcher and matches nothing. Also handle `play <name>, <her|his|their> …`.
  Anchor the rewrite to the captured span so the trailing feature clause
  survives — `text[:m.start(1)] + repaired + text[m.end(1):]`, not a naive
  prefix splice that drops "featuring …".
- **Jev Choice criteria** = the candidates + a `none` option. Selected index
  (or the literal name) must be confident; `none` or low confidence → return
  `{"clarification": "I didn't catch the artist — who did you mean?"}`. Never
  dispatch a guess.
- **Keep the chooser floor conservative (`0.6`). Do not lower it to make a
  stubborn case pass.** Measured live: on genuinely ambiguous phonetic garble
  ("Tuvalu" dmetaphones identically to "Tove Lo" *and* "Duvall") the chooser
  settles near 0.43–0.49 even when it ranks the right answer first. Dropping the
  floor to 0.4 made the case "succeed" — and produced
  `Play the song Whispers Amongst The Oak Trees (feat. Michael Strahan) by
  FlamingoBeats on Apple Music`. A marginal repair does not stay contained: it
  feeds the downstream song-research path, which will confidently invent a
  track. Prefer the clarification.
- **Outage propagation:** `TypeSafeUnavailable` from repair maps to the exact
  UNAVAILABLE string, same as classify/select.

## Confidence-gate the raw fallback (never dispatch garble verbatim)

The bounded raw fallback (pin the exact words to Apple Music when the resolver
returns a clarification but the utterance is a clean single-clause play
request) **must be gated on the transcript's confidence**. Ungated, it defeats
the entire repair layer: the resolver correctly answers "I didn't catch the
artist", and the router overrides the clarification and pins the garbage.

Live bug: `"Play Tuvalu, her latest song featuring Strahan."` at conf 0.255
repaired to *unresolved*, then the raw fallback dispatched the mangled words
verbatim — dry-run was the only thing between the user and Alexa playing
"Tuvalu featuring Strahan". Gate it:

```python
if confidence >= STT_REPAIR_CONFIDENCE_FLOOR and _is_clean_play_clause(text) \
        and not _needs_music_resolution(text):
    # raw pinned fallback allowed
return str(resolution.get("clarification") or "Which song do you mean?")
```

Below the floor the words are suspect → honor the clarification. At/above it,
a clean phrase still falls back verbatim. Test both sides.

## The music gate must fire on every "HA could not handle it" code

HA's HA-Conversation rejection is **not always `no_valid_targets`**. A garbled
music request can come back as `no_intent_match` instead — and a gate wired to
`code == "no_valid_targets"` silently never runs, dropping the turn onto the
generic agent. Live bug: `"Take two balloons, play the song."` (conf 0.373)
returned `no_intent_match`, skipped the Jev music gate entirely, and reached the
generic agent.

Match the set, and keep it a set:

```python
if data.get("code") in ("no_valid_targets", "no_intent_match"):
```

Add a regression that asserts the gate is *called* for `no_intent_match`.

## STT model choice for foreign names (config, not code)

`small.en` is **English-only** and mangles non-English artist names. Set the
model in the gateway drop-in (`HERMES_STT_MODEL`), not in code.

**Correction (2026-09-20, live-measured): `medium` is NOT sufficient for
foreign artist names.** An earlier revision of this reference recommended
`medium` and called `large-v3` "rarely worth the stall". Live captures through
the real gateway disproved that — with `medium`, a request for "Tove Lo …
Stromae" came back as `"Take two balloons, play the song."` (conf 0.373) and
`"Play Tuvalu, her latest song featuring Strahan."` (conf 0.255). John
explicitly chose `large-v3`. Trust the user's call on the accuracy/latency
trade — a voice assistant that mishears the request is not a fast assistant.

- Prefer `large-v3` when the domain names foreign artists/songs. Accept the
  latency; do not talk the user down to `medium` on speed grounds.
- **Pre-download the model before the first live test** —
  `faster_whisper.WhisperModel('<size>', device='cpu', compute_type='int8')`
  in the *gateway's* venv. A first-request download looks identical to a hang.
- Confirm the running process actually has it:
  `tr '\0' '\n' < /proc/$(systemctl --user show hermes-gateway.service -p MainPID --value)/environ | grep HERMES_STT_MODEL`.

This lives in the service env, distinct from the STT-bias trap (below).

**Recognition accuracy is not the only fix — the router must also refuse to
act on a bad transcript.** Better STT reduces garble; it does not eliminate it.
See the confidence-gated raw fallback below.

## Pitfalls

- **Anchor classifier stripping in `_strip_verbs`.** A regex that removes the
  classifier `(?:album|song|playlist)\s+` *unanchored* will strip words in the
  middle of a phrase — live failure: "play latest song featuring Stromae"
  became "latest featuring Stromae" (the "song" got eaten), mangling the target
  before it ever reached catalog research. Strip leading classifiers only
  (`^(?:album|song|playlist)` and a leading `the`), and keep a separate
  trailing `\s+(?:playlist|album)$` for "play the Chill Mix playlist". Add a
  regression asserting mid-string "song" survives.
- `bool('false')` is `True`. Coerce intent flags defensively, and write tests
  that assert behavior on realistic payloads, not aspirational shapes.
- **Unit-test the Jev boundary, not the network.** Monkeypatch
  `music._classify` to return a canned intent dict and `music._catalog` to
  return fixed rows — don't hit real Jev in unit tests. Then separately
  exercise the *real* `_classify`/catalog with a live credential (`model=
  "jev-latest"`) as a manual verification step. Test the clue path with
  `title="Hello", artist="Adele", research=true` — the confirmed-by-catalog
  contract, not raw clue words.
- **Unit tests must also not hit the live artist index.** This is a real
  2.9M-row database on the host, so a test that forgets to stub it becomes
  machine-dependent and *passes or fails by what the DB happens to contain*
  (live bug: a repair test asserted a specific candidate ordering, the unstubbed
  DB returned its own 12 rows, evicted the mocked ones, and the test failed for
  a reason unrelated to the code). Add an autouse fixture in the resolver's test
  module so isolation is the default, and let tests that genuinely exercise the
  index override it explicitly:

  ```python
  @pytest.fixture(autouse=True)
  def _isolate_artist_db(monkeypatch):
      from plugins.voice_stack import music
      monkeypatch.setattr(music, "_duckdb_artist_candidates",
                          lambda term, limit=8: [], raising=False)
      monkeypatch.setattr(music, "_postgres_artist_candidates",
                          lambda term, limit=8: [], raising=False)
  ```
- **Exception propagation.** `_resolve_song`/`_select_song_candidate` can raise
  `TypeSafeUnavailable`. A broad `except Exception: return None` in a parent
  resolver will *swallow it* and turn the exact-match outage string into a
  clarification. Re-raise `TypeSafeUnavailable` explicitly and only let it
  surface at `resolve()` where it maps to the exact string.
- A stale deploy is silent. Before syncing workspace → `$HERMES_HOME/plugins`,
  diff installed vs workspace: the installed artifact may contain newer
  production-only fixes. Sync only after proving the installed version is a
  strict subset (or reconciling the superset), then verify byte-identical
  hashes. Back up the live plugin directory first.
- **Runtime deps follow the gateway env.** Install `typesafe-sdk` into the same
  venv the gateway runs (`/home/john/.hermes/hermes-agent/venv`), and confirm
  `import typesafe_sdk` works there — a plugin dependency in a different venv
  is missing at runtime.
- Exercise the installed module under its real runtime namespace
  (`hermes_plugins.voice_stack`, not `plugins.voice_stack`) to prove the
  deployed artifact actually loads.
- Verify against the *live* catalog and the real Jev client (not only mocked
  unit tests). HTTP-200 dispatch proves dispatch only; the audible "did you
  hear it" check stays with the user on the physical device.