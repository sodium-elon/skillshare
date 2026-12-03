# Playback contract

- Load `music-domain` before starting music, on every channel.
- The only agent playback entry point is `music_playback_dispatch`, using the
  existing `ha_conversation.py --script play_alexa_media` transport internally.
  Do not substitute generic HA calls, raw HTTP, browser playback, Spotify, MCP
  or a terminal invocation of the helper. A block is not permission to bypass.
- Approved spoken commands:
  - `Play the song TITLE by ARTIST on Apple Music`
  - `Play the album TITLE by ARTIST on Apple Music`
  - `Play the playlist TITLE on Apple Music`
  - `Play songs by ARTIST on Apple Music`
  - `Shuffle music by ARTIST on Apple Music`
  - `Play GENRE music on Apple Music`
- Preserve requested era, language, activity, playlist and identity constraints.
  Jev chooses evidence routes, not invented titles, artists or rankings.
  Subjective best/top selections need DJ research before catalog verification.
- Verify the chosen real catalog item before dispatch. Artist vocabulary and
  catalog candidates support STT repair; a fuzzy match does not prove identity.
- Latest means newest catalog release date, not a subjective Jev ranking.
- Render metadata as spoken Alexa language; keep `on Apple Music` explicit.
- Echo 5th Right is the approved default. Unknown/unapproved targets fail closed.
- Only a parsed successful supported-dispatch receipt permits `dispatched`.
  A blocked call, empty affected entities, empty/malformed output or failure is
  not success. Accepted means sent, never audible/playing. Only John confirms
  audible playback. His reported failures are failed outcomes, not dislikes.
- Only the current recording handoff is actionable; historical WAVs are not
  pending requests and must not be batch-transcribed or replayed.
- Record lifecycle on the original request key; never invent a success or use
  the superseded JSON logger.

- The supported dispatch tool observes Alexa/player telemetry after acceptance.
  Inspect `playback_verification`: a correlated Alexa rejection is a failed
  request even if old media remains playing. Matching fresh media verifies device
  playback only. Missing/stale/inconclusive telemetry requires a brief user check;
  acceptance alone cannot finish the playback task. Never blindly replay while
  playback is unverified. A user-reported failure is failed lifecycle evidence.

- A genre request can verify fresh music playback after its correlated command
  without proving a fixed selection identity. Report the observed title/artist.
  For named selections, distinguish music playing from exact identity verified;
  do not describe observed playback as "could not verify it started".
