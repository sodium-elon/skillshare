# Jev-first voice routing: design corrections and verification

These are design requirements and diagnostic lessons, not a claim that the rewrite has shipped.

## Why the prior structure failed

- `Play some jazz music from 2026` was transcribed identically twice but sent to an artist-only planner, which asked for an artist. The routing error was choosing artist retrieval before deciding request type.
- `Play some funk music from 1980s` became `fun music ... audience`; a genre prompt later produced the wrong decade with a higher score. Matching outputs from the same WAV, prompt bias, and a higher score are not proof of recovery.
- `Play a top song by Dolly Parton` became `Say something by Dolly Parton`; the playback gate recognized music but the resolver asked for a title. `One of the best songs` then lost the pending artist. A hardcoded rewrite of this observed garble is not the architectural fix.
- Querying iTunes returned Jolene first. That proves catalog presence and response order, not a popularity chart or objective 'best'.

## Decision and retrieval contract

1. Preserve transcript evidence and its provenance; include only relevant unexpired pending conversation state.
2. Ask a bounded operation Choice before artist DB/catalog retrieval, including queries used to build re-decode hotwords. Operations include named song/album, artist, top/latest track or album, genre/era, collaboration, descriptive identification, clarification, and nonmusic.
3. Ask independent dimensions together where useful. Each question sees the same state, not sibling answers. Code consumes only applicable answers. Include no-match/unclear choices and validate response values/confidence.
4. Code obtains source spans or candidates. Jev may choose among source spans or retrieved identities; it does not generate names or facts. Arbitrary names are not magically available from closed enum questions.
5. Code selects the retrieval method: genre/year/decade does not invoke artist repair; uncertain named identities use DB candidates; latest releases require current online metadata; named tracks require matching title and supplied artist.
6. Only after retrieval may a dependent Jev selection compare candidates. Keep per-slot provenance; prevent a clear featured artist from overwriting an uncertain primary artist.
7. Code preserves constraints and builds the command. Do not silently replace 'latest song' with artist radio or omit the requested era. Unavailable required evidence produces a specific clarification/failure, not a regex/raw fallback.

For 'top' requests, define the selection policy explicitly: documented popularity evidence, an acknowledged recommendation among grounded candidates, or provider handling if supported. Do not label generic search relevance a chart ranking.

## Follow-ups

Keep pending artist/operation scoped to the current voice conversation with an explicit deadline. Carry it into 'one of her best songs' only if still applicable. Clear on a new wake, expiry, completion/cancellation, or subject change. Do not implement global sticky artists. Only the follow-up window times out; wake detection must remain available.

## Capture evidence limits

Healthy RMS/peak means nonzero audio without obvious clipping, not intelligible user speech. Conflicting Whisper transcripts cannot establish that a recording contains only TV or room noise. A speech-energy rise several seconds after wake does not prove Alexa latency or truncation. Record cue dispatch, capture start/end, and observed audible cue separately; inspect the actual WAV with an appropriate audio-capable method or user verification. A fixed sleep before opening capture can itself lose early speech. Treat the historical 2.5-second delay as a hypothesis/workaround, not a universal fix.

## Verification without surprise device actions

Before running tests, isolate HA conversation, channel lookup, Alexa dispatch, TTS, microphone capture, network entry points, and event output. Mocking one HA method is not enough when another route can call real devices. Use temporary log/cache paths; production event logs must not contain pytest fixtures.

Required proof layers:
- Pure/unit tests assert route -> allowed lookup order and forbidden calls, ambiguity/outage handling, constraint preservation, and follow-up expiry.
- Live Jev read-only traces capture input state, operation, relevant probabilities/confidences, selected spans, and proposed lookup. Keep credentials out of artifacts.
- Read-only catalog/DB checks prove returned facts, not acoustic recovery or audible playback.
- Controlled physical voice test proves heard words and intended device behavior. API acceptance is only dispatch acknowledgment.

Use clean text cases AND recorded garble; don't insert the user's later correction into an audio prompt and call the result recovered. Test paraphrases, not just phrases matched by a new regex.

Run a direct canonical `pytest -q -o 'addopts=' tests/` with exit status preserved. If a verification notice appears stale, perform one fresh unpiped run and report actual evidence. Do not repeatedly rerun or claim undocumented tracker behavior. Green mocks do not establish end-to-end success.

## Official conceptual sources

- https://docs.typesafe.ai/concepts/how-to-build-with-system-one.md
- https://docs.typesafe.ai/cookbooks/function_calling.md
- https://docs.typesafe.ai/concepts/state.md
- https://docs.typesafe.ai/primitives/choice.md
- https://docs.typesafe.ai/confidence.md

Read current SDK documentation before implementing. A local skill/reference is not proof that live official docs were consulted. If extraction fails, fetch the documented Markdown with an allowed direct HTTP method; strip MDX presentation boilerplate so the substantive text isn't hidden by truncation.
