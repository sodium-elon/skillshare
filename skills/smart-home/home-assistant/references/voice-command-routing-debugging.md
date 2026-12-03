# Voice Command Routing and Runtime Verification

Use this when a Hermes wake-word/STT plugin must execute Home Assistant commands reliably rather than merely produce conversational text.

## Correct routing order

1. Transcribe audio and retain confidence as telemetry.
2. Send the transcript to Home Assistant's authenticated `POST /api/conversation/process` endpoint first.
3. Explicitly set `agent_id: conversation.home_assistant` when a custom Hermes conversation agent also exists. This prevents recursion back into Hermes.
4. Treat every HA response type except `error` as handled and speak HA's `response.speech.plain.speech`.
5. Fall back to Hermes only when HA explicitly returns `response_type: error` for an unmatched conversational request.
6. Treat transport/auth failures as HA unavailable; do not disguise them as successful LLM handling.

A generic LLM completion is not a command executor. Routing every transcript through one adds latency and may never call HA tools.

## Split execution debugging from speech recognition

When the user reports both wrong execution and bad hearing, do not tune everything at once:

1. Inject the exact intended transcript directly into the installed production routing function.
2. Assert that Hermes fallback is not invoked for a device command.
3. Capture HA's raw `response_type`, speech, `data.code`, and resolved targets.
4. Verify the actual side effect with state—not merely the spoken response. For channel scripts, check both the script's `last_triggered` and the target media player's `media_title`.
5. Make TTS emit one factual confirmation such as `Started CNN.`; avoid pleasantries such as `You're welcome` that can obscure or feed back into the voice loop.
6. Only after text injection works should microphone capture, wake-word false positives, echo suppression, and STT model accuracy be tuned.

This ordering cleanly separates command semantics from acoustics and prevents an STT change from masking a broken executor.

## Assist exposure and script grammar

An entity can have the right friendly name yet remain invisible to HA Conversation. Inspect exposure before blaming routing. In current HA versions, use the dedicated WebSocket commands:

```json
{"id": 1, "type": "homeassistant/expose_entity/list"}
```

```json
{
  "id": 2,
  "type": "homeassistant/expose_entity",
  "assistants": ["conversation"],
  "entity_ids": ["script.channel_cnn_us"],
  "should_expose": true
}
```

Do not update `options.conversation.should_expose` through `config/entity_registry/update`; current schemas may reject that mixed option payload. Use registry update separately for supported metadata such as aliases, and verify the returned value because some entity platforms may ignore aliases.

HA's built-in grammar distinguishes entity verbs from script verbs. An exposed script named `CNN` may resolve for `run CNN` or `activate CNN` while `turn on CNN` returns `response_type: error` with `data.code: no_valid_targets`. A safe adapter pattern is:

1. Send the user's exact phrase first.
2. Only on `no_valid_targets`, match a narrow `turn on <target>` / `switch on <target>` form.
3. Retry as `run <target>` through the same explicit `conversation.home_assistant` agent.
4. Accept the retry only when HA reports success and the resolved target ID is in the `script.` domain.
5. Confirm with the resolved target name (`Started CNN.`), then verify downstream state.

This keeps target resolution and execution in HA while allowing natural TV phrasing. Add a RED/GREEN regression asserting the exact two calls and proving no LLM fallback occurs after the script retry succeeds.

## Never ship a fake confirmation loop

A branch like this is broken:

```python
if confidence < threshold:
    speak(f"Did you say: {transcript}?")
    continue
```

It parrots the transcript, never records the answer, and discards the directive. Unless a real multi-turn confirmation state machine exists, process the transcript normally. Keep confidence for logs/telemetry only.

Pinning the STT language can improve command recognition and avoid language-detection drift. Choose the model after considering host latency and memory, and whether the domain names foreign artists/songs (multilingual `medium`/`large-v3` required; see the STT calibration section below). Pre-download the selected model so the first live request does not pay download cost.

## User-plugin isolation pitfall

Hermes loads user plugins under isolated names such as `hermes_plugins.voice_stack`. A sibling user plugin that is disabled is not importable merely because its files exist under `$HERMES_HOME/plugins/`.

Therefore:

- Do not make an enabled voice plugin import runtime helpers from a disabled `home_assistant` user plugin.
- Put the small HA Conversation client inside the voice plugin, or move truly shared code into an always-loaded core package.
- Add a regression that imports the installed plugin under its real `hermes_plugins.<name>` namespace. Ordinary repository imports like `plugins.voice_stack` can hide this failure.

## HASS_TOKEN/HASS_URL never reach gateway process environ — use dotenv fallback

Hermes gateway processes (default AND every profile gateway) do NOT load
`HASS_TOKEN`/`HASS_URL` into their process environ, even when the credentials
live in `~/.hermes/.env`. The systemd unit has no `EnvironmentFile` and the
process is spawned without those vars exported. So any plugin code that reads
`os.getenv("HASS_TOKEN")` returns `""` at runtime and **silently fails** (e.g.
`play_text_alexa` logs `HASS_TOKEN is not configured` and returns False → no
Echo chime/TTS, while wake-word itself works fine). This is a code-level
pitfall, not a config error.

Established fix pattern — mirror `ha_conversation._get_config()`, which already
does this correctly: when the env var is empty, fall back to reading the shared
`~/.hermes/.env` via `dotenv_values`, then fall back to the default URL.

```python
hass_url = os.getenv("HASS_URL", "").rstrip("/")
hass_token = os.getenv("HASS_TOKEN", "")
if not hass_token:
    try:
        from dotenv import dotenv_values
        shared = dotenv_values(Path.home() / ".hermes" / ".env")
        hass_url = hass_url or str(shared.get("HASS_URL") or "")
        hass_token = str(shared.get("HASS_TOKEN") or "")
    except Exception:
        pass
if not hass_url:
    hass_url = "http://homeassistant.local:8123"
if not hass_token:
    logger.error("HASS_TOKEN is not configured — cannot use <X>")
    return False
hass_url = hass_url.rstrip("/")
```

Rules:
- Every HA client in a voice/gateway plugin must have this fallback, not a bare
  `os.getenv`. When you patch ONE call site, grep for siblings that share the
  bug (this session: `ha_conversation` had it, `play_text_alexa` did not).
- The pattern works for default gateway too, so apply unconditionally — do not
  assume only profile gateways need it.
- Add a regression test that `delenv("HASS_TOKEN")`/`delenv("HASS_URL")`, points
  `Path.home()` at a `tmp_path` containing a `.hermes/.env`, and asserts the
  request resolves from the fallback values (URL + `Authorization` header).
- After patching, restart the gateway (authorization required) and confirm the
  new PID is active with the port bound. Then still require physical
  verification (trigger a real wake) before claiming the chime/TTS works — do
  not fire the TTS call unsolicited to test it.

## WebSocket protocol exactness

Both sides must agree on typed messages. If the HA custom integration recognizes `state_ack`, the receiver must not emit a generic `ack`. Add a contract test asserting the exact response type and correlation ID.

## Deployment verification ladder

Green unit tests are necessary, not sufficient. Verify each layer:

1. Run focused RED/GREEN tests for routing, confidence handling, and ACK type.
2. Run the full suite and syntax/diff checks.
3. Identify the actual loaded artifact. Project files may differ from `$HERMES_HOME/plugins/<name>/`.
4. Back up and sync only the repaired installed files.
5. Verify source and installed hashes match.
6. Preload/download the configured STT model.
7. Restart only after explicit user authorization.
8. Confirm a new gateway PID and inspect the running process environment for model/language settings.
9. Check the voice WebSocket health endpoint.
10. Execute a harmless live HA conversation query through the installed plugin and assert the Hermes fallback was not invoked.
11. Inspect post-restart logs for `Voice pipeline error`, import failures, and tracebacks. A service being `active` does not prove the background voice thread works.

If runtime verification exposes a new defect, fix it, rerun the full suite, resync the installed artifact, restart under the existing authorization scope, and verify again. Never report the first restart as success merely because systemd stayed green.

## Tool-capable fallback without device guessing

`PluginContext.llm.complete()` is a raw model completion, not the Hermes agent loop: it has no web or HA tools. Never present it as tool-capable AI.

Routing policy:

1. Send every transcript to `conversation.home_assistant` first.
2. If HA handles it, return HA speech and verify side effects when practical.
3. If HA rejects a device-like imperative (`turn`, `switch`, `power`, `start`, `stop`, `open`, `close`, `lock`, `set`, `play`, `pause`, etc.), return HA's failure. Do **not** hand it to a general agent to guess a different device.
4. If HA rejects a non-device question, use a full tool-capable Hermes turn with web + Home Assistant tools.
5. If the plugin API has no supported full-agent method, an isolated `hermes chat -Q --source tool -t web,homeassistant` subprocess is a workable edge adapter. Set `HERMES_VOICE_AUTO_ENABLE=false` and `HERMES_HA_WS_ENABLED=false` in the child environment to prevent nested microphones and port collisions. Strip `session_id:` metadata from spoken output. Keep raw `ctx.llm` only as degraded fallback if the full turn fails.

For entity vocabulary, prefer HA-native resolution over AI mapping. Check Assist exposure with `homeassistant/expose_entity/list`. Some integrations ignore registry `aliases`; verify read-back. If aliases remain null, use a stable registry name override such as `TV` while preserving the entity ID. Then prove `off -> conversation command -> accepted on-state` through the LLAT. A successful service call alone is not proof; inspect final state and the resolved entity ID.

## Deterministic Alexa media fallback after `no_valid_targets`

The device-command safety guard must distinguish an unresolved device guess from a deterministic media request. A transcript such as `Play Nelly Furtado` may be transcribed perfectly, sent to HA first, and rejected with `no_valid_targets` because it names media rather than an entity. Holding every `play` command at HA makes a known configured Echo unusable.

Safe routing order:

1. Send the exact transcript to `conversation.home_assistant` first.
2. Let the live channel resolver try the target first so `play CNN` still selects a verified `script.channel_*` when one exists.
3. Only after both paths fail with `no_valid_targets`, match a narrow `play <non-empty query>` form.
4. Require an explicitly configured Alexa media-player entity; never invent or dynamically guess a speaker for the wake-word path.
5. Call HA `media_player.play_media` with that entity, `media_content_type: custom`, and the original play command as `media_content_id`.
6. Treat only an HTTP-successful service call as accepted. On failure, report failure and do not escalate the imperative to a general agent.
7. On success, return a silent acknowledgement from the router. Speaking “Playing…” through the same Echo immediately afterward can interrupt the requested music; playback itself is the acknowledgement.
8. Add a RED/GREEN regression proving HA receives first refusal, the live-channel resolver does not match, the configured Echo gets the exact command, and the full agent is never invoked.

For deployment, compare workspace and installed plugin files before syncing. A production plugin may contain newer emergency fixes than its workspace; blindly copying the workspace can regress unrelated Alexa behavior. Reconcile the newer artifact into canonical source, reapply the tested change, run the complete suite, then sync only after hashes and diffs are understood.

## No-target triage: capability, entity, exposure, resolver

**HA's rejection code is not always `no_valid_targets`.** A garbled or
ungrammatical utterance often returns `no_intent_match` instead. Any router
branch keyed to a single code silently skips the other — live bug: the music
gate was wired to `code == "no_valid_targets"`, so `"Take two balloons, play the
song."` came back `no_intent_match`, never reached the music path, and fell
through to the generic agent. Match the set
(`in ("no_valid_targets", "no_intent_match")`) and add a regression asserting
the gate is reached for each code.

When HA returns a no-target code, do not treat every failure as the same problem. Check these layers in order:

1. **Capability exists:** inspect the live service/intent surface (for example, `light.turn_on` or `weather.get_forecasts`) and its actual accepted fields.
2. **Live entity exists:** list the relevant domain from `/api/states`. A service existing does not mean there is anything it can control. Example: HA can expose `light.turn_on` while having zero `light.*` states.
3. **Entity is exposed to Assist:** query `homeassistant/expose_entity/list` and summarize exposure by domain. Distinguish “zero live entities” from “live but not exposed”; they require different fixes.
4. **Resolver matches the transcript:** compare the exact STT text with the live friendly name, registry name/aliases, and raw HA Conversation response.

This prevents two common misdiagnoses: blaming the voice router when HA has no target, and claiming entities are merely unexposed when they do not exist in HA at all.

### Scope discipline during inspection

“Check whether HA can do this” authorizes read-only discovery and exact intent probes; it does **not** authorize adding a hardware integration, pairing a bridge, or bypassing HA through another backend. Do not advance a discovered config flow (Hue, Matter, etc.) unless the user explicitly asks to integrate it. If an exploratory flow was started without authorization, cancel it and verify no config entry was created.

Respect the user’s requested boundary:

- Prefer HA’s existing live and exposed capabilities.
- Do not route directly to Hue/OpenHue/Alexa merely because HA has no target.
- Do not create phrase hacks to conceal missing entities.
- For device imperatives rejected by HA, hold at HA rather than let a general LLM guess.
- Explain whether the gap is capability, entity registration, exposure, or name resolution.

## Remote/generated script drift

When channel scripts come from an included/generated YAML file, compare three layers before blaming Assist:

1. The generated file contains the expected script key and alias.
2. The live entity exists and its `friendly_name` matches the file.
3. The entity is exposed to the `conversation` assistant.

A remote updater can leave the file newer than the live Script integration. Typical evidence: a new script exists in `channels.yaml` but has no live entity, while an edited alias still shows its old live friendly name. Call `script.reload`, verify the entity appears with the new name, then expose any newly created entity through `homeassistant/expose_entity`.

Removed/renamed YAML scripts can also survive as restored `unavailable` registry ghosts. If one remains exposed, HA Conversation may resolve it and return `action_done` even though no runnable sequence exists—the spoken “Started” is then false. Compare the resolved target ID against the generated YAML and live state. Unexpose the stale entity, give the replacement live entity a stable registry name matching the spoken vocabulary, expose that replacement, and verify both its `last_triggered` and the downstream media state.

Also account for STT number normalization. Whisper may transcribe a configured alias such as `France Three` as `France 3`, while HA's local entity matcher does not consider those equivalent. After the normal `run <target>` script retry fails, a voice adapter may retry standalone digits as words through the same HA Conversation agent. Accept success only when HA resolves an actual `script.*` entity; never map directly to an unverified device.

### Dynamic channel catalogs

Do not treat a remotely generated channel catalog as static Assist vocabulary. Manual registry renames, exposure repair, and cache clearing are not viable when scripts are added, removed, or renamed frequently.

For unresolved channel commands:

1. Query HA's current `/api/states` on that turn.
2. Consider only available `script.channel_*` entities; ignore restored `unavailable` ghosts.
3. Normalize the STT target and live friendly names without a channel map: case-fold, remove punctuation/spacing, and normalize standalone number words/digits (`TV4` ↔ `TV 4`, `France 2` ↔ `France Two`, `TF1` ↔ `TF ONE`).
4. Require exactly one live match.
5. Execute that entity through HA's authenticated `script.turn_on` service.
6. Compare `last_triggered` before/after and verify the downstream media player's title changes before saying “Started.” If verification fails, say the channel did not switch.
7. Keep HA Conversation as the first general command path, but use the live resolver after `no_valid_targets` or a short bare channel utterance before escalating to an LLM.

The resolver must have no persistent entity cache and no hardcoded channel-name table. The current HA state is the source of truth.

### Spoken clarification follow-ups

If a spoken response asks a question, returning immediately to wake-word mode breaks the conversation. After blocking TTS playback finishes, wait only for a short echo tail, play an audible cue, and open one immediate STT window without another wake word. Bound chained clarification turns (for example two) and return to normal wake mode after a statement, silence, low-confidence discard, or the limit. Test that one wake detection can drive `TV4` → spoken question → `Yes` → final response.

## Physical-presence gate for remote wake-word tests

Before asking the user to speak during a capture, establish whether anyone is physically near the microphone. A timed recording with no local talker proves only that the room was quiet; it does **not** prove that login, ALSA, PipeWire, the codec, or the wake model is broken. Chat delivery also makes “say it now” timing unreliable unless recording starts before the instruction and runs long enough to overlap the response.

When nobody is present but a controllable speaker is physically near the microphone:

1. Start a bounded recording through the exact production source.
2. Make the nearby speaker play the exact wake phrase once.
3. Check the wake service, satellite-to-gateway bridge, and production voice-event log for a real wake event.
4. Distinguish the wake phrase from the follow-up command window. A wake event followed by an empty/low-confidence discard is a successful wake-path test, not a failure.
5. Treat synthetic playback as proof of the acoustic wake chain only. It does not calibrate human speech recognition, room acoustics, echo cancellation, or natural speaking distance.

Keep the three mechanisms separate: an Echo used as a **speaker** can acoustically trigger a nearby `Hey Jarvis` microphone; the Echo itself does not adopt `Hey Jarvis` as an Alexa wake word; inbound Alexa-skill turns are a separate cloud path. If the user is remote, ask which physical device is expected to hear them before diagnosing the microphone.

## Microphone gain and waveform integrity

Treat audio as a host/guest boundary. Prove the guest and host captures separately. Useful measurements are quiet/spoken RMS, peak, clipped fraction, DC offset, and spectrogram—not merely nonzero samples.

On PipeWire hosts, a source can combine enormous hardware controls (for example Capture `+30 dB`, Internal Mic Boost `+30 dB`, and source volume above 100%). Remote Pulse clients may capture but receive `Access denied` when changing source gain. SSH into the owning desktop session and set volume with `XDG_RUNTIME_DIR=/run/user/<uid> pactl ...`.

Do not rely on raw `amixer` edits while WirePlumber owns the route; it can restore them when a stream opens. Set the PipeWire source volume while the real gateway stream is active, then close/reopen voice mode and verify the setting survives. Preserve original gain for rollback.

Pulse can deliver float samples beyond `[-1, 1]`. Direct multiplication and `astype(int16)` wraps over-range positives into negative PCM and destroys speech. Normalize peaks above unity, clip to `[-1, 1]`, then convert to PCM16. Add a regression asserting monotonic positive samples never wrap negative.

### TTS playback timeout must exceed clip duration

A player timeout equal to a round number can falsely classify valid long speech as playback failure. Diagnose the timing: failures exactly at the subprocess timeout, followed by the retry backoff, indicate the player was killed rather than the audio backend rejecting playback. Probe the generated file with `ffprobe`; if a 30.96-second MP3 is run with a 30-second timeout, both attempts will fail just before completion even when PulseAudio is healthy.

Set playback timeout from the actual clip duration plus a safety margin, with sensible bounds (for example `max(30, duration + 10)`, capped at 120 seconds). Use a longer fallback when probing is unavailable. Verify by replaying the exact failed artifact and requiring the player to exit naturally. Do not blame TTS synthesis when a valid file exists and probes cleanly.

## STT calibration from preserved human audio

Do not tune prompts from imagined phrases. Disable continuous voice, preserve a human WAV, and replay that exact file through competing configurations. Compare plain, VAD, `initial_prompt`, hotwords, and prompt+hotwords with the same model/audio.

A reliable pattern for local HA vocabulary is:

- Pin language (`en`). For *music* requests — which name foreign artists and songs
  ("Tove Lo", "Stromae") — use a **multilingual** model, not an English-only one.
  English-only models (`tiny.en`/`base.en`/`small.en`) collapse foreign proper nouns
  into lookalike English words (observed: "Tove Lo" → "Tupelo", and a trailing
  ", featuring Stromae" clause dropped entirely).
  **`medium` is not enough either — corrected 2026-09-20.** With `medium` live,
  "Tove Lo … Stromae" still came back as `"Take two balloons, play the song."`
  (conf 0.373) and `"Play Tuvalu, her latest song featuring Strahan."`
  (conf 0.255). John chose **`large-v3`**; the earlier "prefer medium" guidance
  here was wrong. Pre-download the model into the gateway's venv before the
  first live test so a multi-GB fetch is not mistaken for a hang.
  Do not re-litigate the user's accuracy-over-latency call.
- Enable Faster-Whisper VAD.
Put representative complete commands in `initial_prompt` (`turn on CNN; start Netflix; ...`).
Put channel, app, room, and device names in `hotwords`.
Never put artist, song, or album names in `initial_prompt`/`hotwords` — Whisper's
initial_prompt is a strong prior and will bias every transcription toward those
exact tokens (observed: baking "Nelly Furtado" caused unrelated speech to keep
transcribing as "Nelly Furtado"). Music targets are resolved at runtime by the
TypeSafe/Jev resolver + Apple catalog, not the STT. These two vars live in
~/.config/systemd/user/hermes-gateway.service.d/voice-stack.conf; edit there,
daemon-reload, restart gateway, then confirm the running PID's environ reflects
the change.
- Keep a low confidence floor (for example `0.15`) that silently drops hallucinations such as `Thanks for watching!`; never resurrect the fake `Did you say...?` branch.

The recorder's RMS pre-gate must not be stricter than real speech. If wake detection succeeds but live state shows `wake_word_detected=true`, an empty transcript, zero interactions, and zero errors, the recorder likely deleted audio as silence before STT. Lower the recorder floor (for example `0.005`) and let VAD + confidence decide. Reset wake state whenever recording is discarded.

For human timing tests, start recording before playing the cue. Then the user cannot miss a post-beep capture window. Preserve and replay the WAV to confirm the voice is physically present.

## Wake listener continuity and audible cues

Score a preserved `Hey Jarvis` sample through the exact production ONNX model and frame size before changing thresholds. Then run the real bounded listener class. If offline and direct listener scores pass but the gateway is intermittent, inspect orchestration rather than lowering the threshold.

A common defect is calling `listen(timeout=5)` repeatedly while `OpenWakeWordEngine.listen()` reloads the ONNX model and tears down/reopens PyAudio on every timeout. This creates blind gaps. Cache the model and keep the microphone stream open across ordinary timeout windows; clean up on detection, stop, or exception. Add a regression proving two consecutive timeouts initialize one model and one stream.

Very short cues can disappear in HDMI/PipeWire startup buffering. Test cue duration physically. If 120 ms is inaudible but 600 ms works, make duration configurable and use the proven value. A player exit code is not evidence that the user heard the tone.

## Domain-profile routing from voice

A full agent turn on the default API server only has the default profile's configured `platform_toolsets`, skills, MCP servers, memory, and project context. It does not automatically inherit a domain profile such as `sportscoach`.

When wake-word requests need profile-owned data or tools:

1. Keep deterministic HA device commands routed to `conversation.home_assistant` first.
2. Classify only narrow domain phrases (for example AlphaRunner, Garmin, personal run stats) and route those to the owning profile.
3. Run that profile's API-server platform on a separate loopback port when gateways are independent (for example default `8642`, sportscoach `8643`). Give its `api_server` platform the required toolsets and MCP server access.
4. Use a separate fixed voice session in that profile so its skills, memory, SOUL, cwd, and database notes load naturally.
5. Keep generic unmatched questions on the default profile; do not duplicate domain skills/data into every profile merely to make voice work.
6. Unit-test both URL selection and phrase routing, then verify the resolved API toolsets before restarting.
7. Restart only the affected gateways with explicit authorization, then inject exact text through the installed voice plugin before testing microphone/STT.

A common diagnostic: `GET /v1/toolsets` can reveal that an API-server voice agent was intentionally limited to `web` + `homeassistant`, even while CLI/Telegram had terminal, file, skills, and MCP tools. Fix the platform-specific toolset configuration rather than blaming the model.

### Deploy profile routing as one transaction

Never activate the caller before its routed profile is live. A configured secondary API plus a restarted default gateway creates a half-deployment: classification succeeds, the profile connection fails immediately, and fallback behavior hides the defect.

For every routed profile, complete and verify this sequence before calling the feature fixed:

1. Configure the profile API on a unique loopback port and grant its required toolsets/MCP servers.
2. Ensure API authentication is present in that profile without printing the secret.
3. Restart the **secondary/profile gateway first** under explicit authorization.
4. Verify a new PID, listening port, `/health`, toolsets, skills, and one self-contained domain query.
5. Only then restart the default voice gateway and inject the exact routed transcript.
6. Test a follow-up/correction in the same profile session when the feature promises conversational continuity.
7. Verify source data independently; profile prose is not evidence.

Profile-owned requests must fail closed. If the profile endpoint is unavailable, say that the named profile is unavailable; never degrade to a raw/contextless LLM that can ask irrelevant questions or fabricate domain answers.

### Music domain profile (DJ Yakkuza) and the Jev front gate

Music is a domain, not just a command shape. The dedicated `music` profile,
**Safira Yakkuza / DJ Yakkuza** (Spanish-born modern-music specialist), owns
BOTH playback resolution and music discussion ("what did Stromae release
this year?"). **Implemented and deployed 2026-09-20** — profile live, gateway
`hermes-gateway-music.service` on loopback port 8644 (default 8642, sportscoach
8643), skill `music-domain`, Discord bot `hermes_dj#2264` in `#music` (id
1551256502495477760), 250 tests green. The implementation plan lives in the
voice-plugin workspace at `.hermes/plans/2026-09-20_152400-music-domain-agent.md`;
read it only for the original rationale, not to re-plan already-shipped work.

Architecture decisions already made (2026-09-20 session):

- The regex front door is a fast path only. When it misses, ONE `system_one`
  call with parallel Nouls decides "is this music-related?" and "is this a
  playback request?" — playback → the catalog-verified resolver; music but not
  playback → the music profile via the Sessions API (port 8644 planned;
  default 8642, sportscoach 8643); neither → existing escalation.
- STT repair is select-never-generate: below a confidence floor (~0.5), a Jev
  Choice picks the intended artist from **a local ~2.9M-name Postgres artist
  index** (MusicBrainz names + aliases, trigram + dmetaphone; live-catalog and
  the curated vocabulary are fallbacks). "none" or low confidence → ask the user
  to repeat; never dispatch a guess. Keep the chooser floor conservative — it
  was measured that lowering it to force a stubborn case through produced a
  confidently wrong playback command. Build recipe:
  `../../postgres-data-operations/references/musicbrainz-artist-index.md`.
- Confidence is consumed, not just logged: repair-or-clarify, never a silent
  dispatch on a low-confidence transcript.
- Fail closed: TypeSafe outage → the exact `TypeSafe API (Jev)  is
  unavailable` string for the whole turn — no accidental Echo dispatches
  during an outage.

### Verification traffic and monitoring

Direct calls into the installed production router emit normal route/tool events and may appear in the live monitor as a synthetic `turn 0`. Announce this before injection and identify it as verification traffic in the report. Do not let synthetic events masquerade as microphone turns. Avoid TTS unless audible output itself is under test.

### User-facing completion standard

Do not report “fixed” after code/config/tests alone. For voice routing, completion means every dependent runtime was activated, all required ports are listening, exact text reached the intended backend, and the final external side effect or source-data answer was independently verified. If restart authorization is pending, say **installed but inactive**, not fixed.

### Alexa music requests after HA target rejection

A transcript such as `Play Nelly Furtado` can be recognized perfectly yet fail when the no-lie guard holds every `play` imperative inside HA after `conversation.home_assistant` returns `no_valid_targets`. Handle this as a deterministic media command, not an LLM fallback:

1. Let HA Conversation and the live channel resolver run first, so `play CNN` can still resolve a real channel script.
2. Only after `no_valid_targets` and no verified live channel match, recognize the narrow `play <artist/song>` form.
3. Require an explicitly configured Alexa media-player target; never guess a speaker.
4. Call HA `media_player.play_media` with `media_content_type: custom` and the original command as `media_content_id`.
5. Treat the playback side effect itself as acknowledgement. Do not send a second Alexa TTS response that interrupts the requested music.
6. Represent silent success explicitly in the pipeline (for example a dedicated sentinel). Complete normal turn bookkeeping: update the refractory timestamp, increment interactions, clear `wake_word_detected`, and reset follow-up state. A generic empty string must not silently skip state cleanup.
7. Add a RED/GREEN regression for the exact transcript, configured target, no agent fallback, silent TTS behavior, and completed pipeline state.

When no audible wake cue is required, support a true `none`/`off` cue mode. Do not use a punctuation-only Alexa announcement as a decorative cue when it delays command recording or leaks Echo audio back into the microphone. Alexa can remain the answer/music speaker while the pre-command cue is disabled.

However, `none` is not a neutral UX choice. Without acknowledgement, users reasonably interpret a successful wake as failure or speak the command before the downstream recorder has opened. Diagnose this boundary before touching thresholds:

- If the wake host logs a detection and the voice event log shows `wake` followed by an 8-second `record`, wake transport is healthy.
- If that turn ends in `no_speech` / `empty_transcript` at normal ambient RMS, first run a controlled attempt with a deliberate two-second pause after the wake phrase. This distinguishes command-window timing from failed wake detection.
- Do not report “Hey Jarvis is not responding” when detections reach the pipeline; state precisely that wake succeeds but command capture is empty.
- If the pause test succeeds, restore deterministic acknowledgement without reintroducing remote-speaker contamination. Prefer a cue emitted at the microphone/wake host, or buffered/preroll audio that preserves speech spoken immediately after the wake phrase. A network Alexa announcement is the wrong side of the recording boundary.
- Physically verify both user-visible acknowledgement and transcript capture. API success alone is not proof.

Music routing correction: earlier raw-transcript passthrough guidance above is superseded. Interpret music intent into structured metadata, research lyrics/descriptive clues and current releases online, and cross-check catalog results before constructing a precise command locally with an explicit `on Apple Music` suffix. Never rely on model memory for latest releases or let the resolver freely generate device actions. Preserve verified live-channel priority. Apple Music supports songs and albums; failed individual requests do not prove a platform-wide limitation. HTTP success proves dispatch only; stale Alexa Media Player `idle` metadata does not prove transport failure either. Verify actual heard playback with the user and fresh metadata when available. Do not migrate integrations or reset account links without evidence.

## Hear-first voice test lab (dry-run)

When the user reports "it played something completely different", do not debug
the resolver against an imagined phrase — the STT transcript is the actual
resolver input, and it can bear no resemblance to what the user said. Debug in
two phases:

**Phase 1 — separate the layers before speaking.** Against the live
gateway-process env (not config files — a systemd drop-in can hold stale
values the agent forgot), check:

1. `HERMES_STT_MODEL` — English-only models (`*.en`) mangle foreign artist
   names into English lookalikes; music needs a multilingual model.
2. `HERMES_STT_INITIAL_PROMPT` / `HERMES_STT_HOTWORDS` — for baked-in artist
   names. Whisper's initial_prompt is a strong prior; stale calibration with
   "Nelly Furtado"/"Justin Bieber" caused *every* music-ish utterance to
   transcribe as one of those two names even when the user said neither. Strip
   artist names from both vars; keep only channel/app/room/device vocabulary.
3. The live `voice_events.jsonl` transcript for the user's actual turn — the
   ground truth of what the resolver received. Verify the resolver directly on
   the *intended* phrase too; a resolver bug and an STT bug can coexist, and
   only the intended-phrase test isolates the resolver.

**Phase 2 — speak, capture, analyze.** Get user confirmation of the exact
sentence they said, then run repeated live captures:

1. Record the `voice_events.jsonl` baseline line count before the test.
2. User says the wake phrase + sentence; then pulls new events and shows:
   transcript + confidence → routed path → the exact command that would go to
   Alexa (or clarification).
3. Dry-run mode (`HERMES_VOICE_DRY_RUN=1` in the systemd drop-in) must guard
   **every playback-capable route**, not merely the happy-path resolver. A
   mangled transcript can miss the verb regex and reach a semantic gate or
   general-agent fallback; if either can call HA/Alexa, the lab is not dry.
   During lab mode, route music playback through the Jev gate + resolver and
   return/log `I would ask Alexa to …`; block agent tool side effects. Verify
   from `voice_events.jsonl` and `agent.log` that no `ha_call_service` or media
   dispatch occurred before inviting the user to speak.
4. Report both sides: what the user *said* vs what STT *heard* (the accuracy
   gap), and separately whether the resolver maps the clean text correctly
   (the logic gap). A green resolver + a 0.3-confidence transcript means the
   remaining defect is acoustic, not code.

## Collaboration phrases with a named primary artist

"Play the latest song by Tove Lo, featuring Stromae" names a primary act
(Tove Lo) AND a featured guest (Stromae). The featured artist must never
override the primary: anchor the catalog search to the primary artist and keep
only tracks where both appear. Without a primary ("latest song featuring
Stromae"), rank the featured artist's own collaborations by releaseDate. Both
shapes must be tested separately — one live session shipped the featured-only
ranking for a primary+featured request and dispatched the wrong artist's newer
collab to the Echo.

## Voice-loop confusion source triage

"Alexa/Apple Music played the wrong thing" has three distinct causes with
different fixes — identify which before changing anything:

1. **STT bias** (transcript contains names the user never said, repeatedly the
   same names) → stale artist names baked into `HERMES_STT_INITIAL_PROMPT` /
   `HERMES_STT_HOTWORDS` in
   `~/.config/systemd/user/hermes-gateway.service.d/voice-stack.conf`. Remove
   the names, daemon-reload, restart, confirm via `/proc/<PID>/environ`.
2. **STT accuracy** (transcript is a mangled version of what the user said,
   e.g. "Stay to the loop. Featuring Stormlight.") → multilingual model
   upgrade or mic/level tuning. Resolver is innocent.
3. **Resolver logic** (clean transcript mapped to the wrong command — verify
   by running the resolver on the exact intended phrase) → fix the mapping
   code and add a regression test.

Do not fix #2 or #3 by patching the other. A wrong-artist answer from a
perfect transcript is always #3; a hallucinated artist the user never
mentioned is always #1.

The full design — structured-intent safety boundary, reject-on-sight rules, the raw-clue-phrase trap, live-catalog latest-album resolution, and command construction — lives in `../alexa-music-resolver.md`.

## Operational boundary

A healthy gateway listener with zero HA WebSocket clients means the Hermes endpoint is available but the HA custom integration is not connected. Direct HA Conversation API routing can still work. Reconnecting/reloading the HA custom integration is an HA-side task; do not blur that boundary.
