# Recorded-voice music handoff: lessons from the Dolly failure

John rejected the layered `resolve -> artist repair -> catalog -> clarify` voice
architecture after repeated "Dolly Parton" requests only asked him to repeat.
A mocked fallback test going green was not evidence of audible success.

## Target boundary

- Hey Jarvis captures a WAV and an initial transcript. Jev makes ONE bounded
  music-related judgment (including questions/discussion), before HA can consume
  a music turn. Nonmusic keeps normal HA/general routing. No router-side
  playback-vs-discussion or artist decision tree on the recorded voice path.
- On music, hand the original WAV to DJ Yakkuza. DJ independently transcribes
  and handles music retrieval/playback. Initial STT text is suitable for the
  music gate, NOT proof of the artist's identity.
- Inspect the receiving API: the Sessions API snapshot in this investigation
  accepted text and image parts, not WAV input. The shared host permits a
  synchronous local-file handoff, but a path in a prompt is merely a *request*
  to read audio. Verify DJ actually invokes the reader, records a transcript,
  and completes BEFORE the voice callback finalizes its temporary WAV.
- A dedicated, read-only DJ audio helper can use a separately cached Whisper
  model, validate a short WAV, and avoid printing secrets/retaining audio. A
  second decode of the same WAV is not independent acoustic evidence and a
  stronger model still needs real evaluation; never force Dolly from a hint.
- Check the capture STT confidence floor: if the first transcript is discarded
  before routing, Jev and DJ never see the recording. Gate and cleanup/error
  paths need tests without speaker, HA, mic, or production event side effects.

## Pre-routing discard and bounded recovery

Three real post-chime music requests were dropped BEFORE Jev/DJ by the default
profile's base-STT floor (0.15). All times below are local CEST; event logs and
VM `date` are UTC, so convert before reporting a turn.

- Dolly Parton (22:47): initial “Please don't attack me” at 0.052. Medium
  read-only replay heard “They told the party”; large-v3 did not recover Dolly.
- Samantha Fox (22:55): initial “Today, it's not that hot” at 0.10. Medium
  heard “Great. Smash that box.”
- The Beatles (23:00): initial “Thanks for watching” at 0.087. Medium heard
  “Face the beaters.” Jev judged that alternate phrase music-related in a
  read-only probe. Whole-phrase DuckDB fuzzy results did not include The
  Beatles; a query on “the beaters” did, but the router did not need to choose
  an artist to make a music/not-music decision.

The failure boundary was wake → record → discard; the bridge wasn't called.
A local replay of the revised path with the Beatles WAV, a real medium decode
and real Jev gate, but a MOCKED DJ call, yielded a music verdict and the original
WAV in the DJ handoff. This establishes the bridge seam, not DJ tool execution
or audible playback. Never substitute the user's hindsight artist as an STT
prompt or treat DuckDB presence as proof of speech.

The targeted recovery keeps the original WAV alive for an opted-in low-confidence
voice callback, independently re-listens once (artist-agnostic) to provide Jev
gate text, and passes the original WAV to DJ only on a positive music verdict.
The default floor remains for non-opted-in callbacks. Empty/error/nonmusic
re-listen fails closed; do not pass low-confidence rubbish to HA. Isolate
speaker/HA and production event logs in tests. Verify the actual post-deploy
turn's `heard`/`stt_redecode`/`route` events before claiming success.

## Verification ladder

1. Unit tests: gate only asks music yes/no; music WAV reaches DJ before HA and
   resolver; nonmusic goes to HA; outage fails closed; WAV exists during sync
   handoff and is removed after; path validation and no raw dispatch.
2. Read-only integration: exercise actual DJ-side WAV reader and inspect the
   independent transcript and Jev music verdict. A mocked `_run_full_agent`
   proves routing only, not that DJ opened the WAV or could play it.
3. Deploy only within authorization; installed `~/.hermes/plugins/voice_stack/`
   is distinct from repository. Verify loaded gateway code after authorized
   restart, then request controlled physical playback confirmation from John.

If a command is explicitly denied, stop that workflow; do not rephrase or use a
wrapper to achieve the denied outcome. A later user request for testing permits
that test, not a silent gateway restart or deploy.
