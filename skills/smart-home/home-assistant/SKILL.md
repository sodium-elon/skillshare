---
name: home-assistant
description: "Set up and manage Home Assistant integration in Hermes: device control toolset + gateway event platform. Token setup, config.yaml event filtering, and understanding the dual nature of the integration."
version: 1.2.0
author: agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [smart-home, home-assistant, home-automation, IoT, gateway]
---

# Home Assistant Integration

Hermes integrates with [Home Assistant](https://www.home-assistant.io/) in two
distinct ways, both activated by a single `HASS_TOKEN`:

1. **Smart home toolset** — four LLM-callable tools for querying and controlling
   devices via the HA REST API (`ha_list_entities`, `ha_get_state`,
   `ha_list_services`, `ha_call_service`).
2. **Gateway platform** — subscribes to real-time state changes via WebSocket
   and forwards matching events to the agent as messages.

## When to Use

- Setting up HA device control from Hermes (lights, climate, sensors, covers, etc.)
- Configuring reactive automations (e.g., "when the front door opens, turn on the hallway lights")
- Troubleshooting HA connectivity or event delivery issues
- Answering "do I need config.yaml changes for HA?"

## Setup Workflow

### 1. Create a Long-Lived Access Token

1. Open Home Assistant → your **Profile** (bottom left, click your name)
2. Scroll to **Long-Lived Access Tokens** → **Create Token**
3. Name it "Hermes Agent" and copy the token

### 2. Add Environment Variables

Edit `~/.hermes/.env` (or the profile's `.env`):

```bash
# Required: Long-Lived Access Token
HASS_TOKEN=eyJhbGciOi...

# Optional: HA URL (default: http://homeassistant.local:8123)
HASS_URL=http://192.168.1.100:8123
```

:::warning
The token MUST be a Long-Lived Access Token, not a short-lived UI session token.
Short-lived tokens will produce `401 Unauthorized` on REST calls.
:::

### 3. Enable the Toolset

The `homeassistant` toolset is enabled by default in most platform configs.
Verify:

```bash
hermes tools list | grep homeassistant
```

If not enabled:

```bash
hermes tools enable homeassistant
```

The toolset auto-activates when `HASS_TOKEN` is set — the tool's `check_fn`
returns `bool(os.getenv("HASS_TOKEN"))`.

### 4. Restart the Gateway

Env changes only apply on process start. From a separate shell:

```bash
systemctl --user restart hermes-gateway
```

Or send `/restart` from within a gateway session (Telegram/Discord).

## Key Distinction: Toolset vs Gateway Platform

Many users conflate these two. They serve different purposes:

| | Toolset | Gateway Platform |
|---|---|---|
| **Direction** | Agent → devices (control) | HA events → agent (reactive) |
| **Interface** | LLM tool calls | WebSocket subscription |
| **Response output** | Results returned to current chat | Persistent notifications in HA |
| **Config needed** | `.env` only | `.env` + `config.yaml` watch filters |
| **Activation** | `HASS_TOKEN` presence | `HASS_TOKEN` presence (auto-enabled) |

### The gateway platform is NOT a chat interface

The HA platform is event-driven, not conversational:
- **Inbound:** state changes (door opens, temp changes) → forwarded as messages to the agent
- **Outbound:** agent responses → delivered as HA persistent notifications (notification panel, not a chat window)

For actual back-and-forth chat, use Telegram/Discord. The HA platform is for
reactive automations triggered by device state changes.

## Gateway Platform: Event Filtering (config.yaml)

:::danger Required Configuration
By default, **no events are forwarded**. Without at least one of `watch_domains`,
`watch_entities`, or `watch_all`, a warning is logged at startup and ALL state
changes are silently dropped.
:::

Add to `~/.hermes/config.yaml`:

```yaml
platforms:
  homeassistant:
    enabled: true
    extra:
      watch_domains:
        - climate
        - binary_sensor
        - alarm_control_panel
        - light
      watch_entities:
        - sensor.front_door_battery
      ignore_entities:
        - sensor.uptime
        - sensor.cpu_usage
        - sensor.memory_usage
      cooldown_seconds: 30
```

| Setting | Default | Description |
|---------|---------|-------------|
| `watch_domains` | *(none)* | Only watch these entity domains |
| `watch_entities` | *(none)* | Only watch these specific entity IDs |
| `watch_all` | `false` | Receive ALL state changes (noisy, not recommended) |
| `ignore_entities` | *(none)* | Always ignore these (applied before domain/entity filters) |
| `cooldown_seconds` | `30` | Min seconds between events for the same entity |

**Tip:** Start with a focused set — `climate`, `binary_sensor`, and `alarm_control_panel`
cover the most useful automations. Use `ignore_entities` to suppress noisy sensors.

## The Four HA Tools

| Tool | Purpose |
|------|---------|
| `ha_list_entities` | List entities, optionally filtered by domain or area |
| `ha_get_state` | Get detailed state + attributes of a single entity |
| `ha_list_services` | List available services/actions for device types |
| `ha_call_service` | Call a HA service to control a device |

### TV Channels and `media_player.select_source`

For TV-channel requests, first inspect the target media player. Call `media_player.select_source` **only** when the entity both supports source selection and exposes the requested value in its `source_list` attribute.

`media_player.firedroid` specifically does **not** support source selection and has no `source_list`. Its channels are Home Assistant scripts. For example, LCI is selected with:

```
ha_call_service(domain="script", service="turn_on", entity_id="script.channel_lci")
```

If a Home Assistant action returns `ServiceNotSupported` (or another API failure), treat the action as failed. Do not say that device state changed unless the service succeeded and a follow-up state query verifies the expected outcome.

### Common Service Patterns

```
# Lights
ha_call_service(domain="light", service="turn_on", entity_id="light.living_room",
    data={"brightness": 128, "color_name": "blue"})

# Climate
ha_call_service(domain="climate", service="set_temperature",
    entity_id="climate.thermostat", data={"temperature": 22, "hvac_mode": "heat"})

# Covers
ha_call_service(domain="cover", service="close_cover", entity_id="cover.garage")
```

## Security Restrictions

The following service domains are **blocked** to prevent arbitrary code execution:

- `shell_command` — arbitrary shell commands
- `command_line` — sensors/switches that execute commands
- `python_script` — scripted Python execution
- `pyscript` — broader scripting integration
- `hassio` — addon control, host shutdown/reboot
- `rest_command` — HTTP requests from HA server (SSRF vector)

Entity IDs are validated against `^[a-z_][a-z0-9_]*\.[a-z0-9_]+$` to prevent injection.

## HAOS Custom Integrations and API-Driven Config Flows

When a configured `HASS_TOKEN` is available, prefer Home Assistant's authenticated APIs over asking the user to complete avoidable UI forms.

### Official Terminal & SSH add-on

- `authorized_keys` must contain the exact public key as a YAML/list item.
- The official add-on disables key authentication when `password` is non-empty. Use either keys or password, not both.
- For agent access, keep `password: ""`, restart only the Terminal & SSH add-on, and verify with `ssh -o BatchMode=yes root@<ha-host> true`.
- Never reuse or retain a password exposed in a screenshot/chat.

### Config-flow REST API

Home Assistant 2026.7 may return `unknown_command` for the older WebSocket command `config_entries/flow/init`. Use the authenticated REST flow manager instead:

1. `POST /api/config/config_entries/flow` with `{"handler":"<domain>","show_advanced_options":false}`.
2. Read `flow_id` from the returned form.
3. `POST /api/config/config_entries/flow/<flow_id>` with the integration's exact user-input schema.
4. Sanitize output: never print tokens or raw config-entry data.
5. Verify via `GET /api/config/config_entries/entry`, filtering to safe metadata (`entry_id`, `domain`, `title`, `state`).

For options flows:

1. `POST /api/config/config_entries/options/flow` with `{"handler":"<entry_id>"}`.
2. Submit each returned step to `/api/config/config_entries/options/flow/<flow_id>`.
3. Reload only that entry with `POST /api/config/config_entries/entry/<entry_id>/reload`.

If a custom component registers HTTP/static routes, registration must be idempotent across config-entry reloads. Otherwise remove/recreate or reload can fail with `RuntimeError: Added route will never be executed, method GET is already registered`. Add a regression test and guard registration with a `hass.data` marker.

## Verification

After setup, verify connectivity:

```bash
# Check if HA is reachable
curl -H "Authorization: Bearer $HASS_TOKEN" "$HASS_URL/api/" 
# Should return: {"message": "API running."}

# List entities to confirm token works
curl -H "Authorization: Bearer $HASS_TOKEN" "$HASS_URL/api/states" | python3 -m json.tool | head -30
```

From within Hermes, verify the toolset loaded:

```
ha_list_entities(domain="light")
```

## Pitfalls

### TV channel switching is integration-specific

Do not assume a TV channel is a selectable Home Assistant `source`. Before calling `media_player.select_source`:

1. List `media_player` entities and identify the one actually playing.
2. Inspect its attributes for `source` / `source_list` and current `media_title`.
3. Call `select_source` only when the requested channel appears in `source_list`, using its exact advertised name.
4. Re-read state afterward and confirm the source or media title changed.

Some Fire TV, IPTV, and custom media-player integrations advertise `select_source` but do not implement it reliably. A server-side error means the channel was not switched; never report success. When no usable source list is exposed, use the integration's actual control path instead, such as a supported app intent, an IPTV service/API, or a preconfigured Home Assistant script.

### `hermes config set` serializes lists as JSON strings

When using `hermes config set` for list-type config values (e.g.,
`platforms.homeassistant.extra.watch_domains`), the value gets stored as a
**JSON string literal** instead of a proper YAML list:

```yaml
# What hermes config set produces (WRONG):
watch_domains: '["climate", "binary_sensor"]'

# What you actually need (CORRECT):
watch_domains:
  - climate
  - binary_sensor
```

The HA gateway adapter may not parse the string form correctly, silently
dropping events. Fix options:
- **`hermes config edit`** — opens the file in `$EDITOR`, write the YAML by hand
- **Python + PyYAML script** — load the config, fix the types, dump back:
  ```python
  import json, yaml
  with open("/home/john/.hermes/config.yaml") as f:
      cfg = yaml.safe_load(f)
  extra = cfg["platforms"]["homeassistant"]["extra"]
  for key in ("watch_domains", "ignore_entities"):
      if isinstance(extra.get(key), str):
          extra[key] = json.loads(extra[key])
  with open("/home/john/.hermes/config.yaml", "w") as f:
      yaml.dump(cfg, f, default_flow_style=False, sort_keys=False)
  ```

### `patch` tool blocks writes to config.yaml

The `patch` tool refuses to write to `~/.hermes/config.yaml` — it's a
security guard. Use `hermes config set` for scalar values, `hermes config edit`
for manual edits, or a Python script with PyYAML for complex/nested structures.

## Troubleshooting

### "No events are being forwarded"
- Check `config.yaml` has `platforms.homeassistant.extra.watch_domains` (or `watch_entities` or `watch_all`)
- Confirm gateway was restarted after config changes
- Check gateway logs: `grep -i "homeassistant\|hass" ~/.hermes/logs/gateway.log | tail -20`

### REST auth failing (401 Unauthorized)
- Token must be a Long-Lived Access Token, not a session token
- Verify no stray quotes around the token in `.env`
- Verify URL includes scheme + port: `http://homeassistant.local:8123`

### Toolset not appearing
- Confirm `HASS_TOKEN` is set in the active profile's `.env`
- Run `hermes tools list | grep homeassistant` — should show ✓ enabled
- Restart gateway or `/reset` to pick up env changes

## Voice Bridge and HAOS Deployments

For wake-word command routing, confidence handling, plugin-isolation
pitfalls, exact ACK contracts, installed-artifact synchronization, the
post-restart verification ladder, domain-profile routing from voice
(sportscoach pattern; approved music/Meloman plan), STT-bias and
voice-loop confusion triage, the live dry-run test lab, and the
HASS_TOKEN/HASS_URL dotenv-fallback pattern (env is never loaded into the
gateway process — plugin HA clients must fall back to ~/.hermes/.env),
follow `references/voice-command-routing-debugging.md`.

For choosing between HA weather entities and external city forecasts, and for
differentially debugging exposed scripts that still return `no_valid_targets`,
follow `references/voice-ha-weather-and-entity-resolution.md`. It includes the
live service-schema checks, Assist exposure/registry comparison, exact-text
replay, state verification, and safe repair order.

For turning natural music speech into reliable Alexa playback commands — the
TypeSafe/Jev (Choice+Noul) decision layer, live-catalog verification (never
model memory), candidate selection for lyric clues, collaboration ("featuring X") resolution,
chained/injected-command rejection, the exact `TypeSafe API (Jev)  is
unavailable` outage contract, and command construction with an explicit
`on Apple Music` suffix — follow `references/alexa-music-resolver.md`.

For building a large, fast artist-name repair index — MusicBrainz extraction,
PostgreSQL authority, native DuckDB read replica, fuzzy/phonetic ranking,
DuckDB configuration, verification, and mandatory staging cleanup — follow
`references/music-artist-index.md`.

When adding an HA custom integration or wake-word/STT/TTS bridge—especially when
Hermes is behind libvirt NAT—follow
`references/hermes-voice-bridge-haos.md`. It covers HAOS SSH authentication,
manual custom-component deployment, systemd socket proxying for port 7860,
modern Hermes user-plugin paths, OpenWakeWord/NumPy compatibility, gateway-only
auto-listening, and end-to-end verification.

Key rules:
- Debug voice failures in two phases: first inject exact text and prove deterministic HA execution plus one factual TTS confirmation; only then tune microphone/STT accuracy. Never mix command-routing changes with acoustic tuning while execution is still unproven.
- Prove HAOS can reach the WebSocket endpoint before configuring the HA entry.
- In the official Terminal & SSH add-on, setting a password disables key login;
  use a quoted `authorized_keys` list item and an empty password.
- Install third-party plugins under `$HERMES_HOME/plugins/`, not the Hermes
  source tree, and avoid enabling duplicate HA tool providers unnecessarily.
- Prefer ONNX wake-word models when TFLite runtime wheels conflict with the
  NumPy version pinned by Hermes; do not downgrade Hermes to accommodate them.
- Restart the Hermes gateway or HA Core only with explicit authorization, then
  verify process stability, logs, listening ports, and created entities.

## Current-Request Voice Dialogue Contract

John's current instruction is the task boundary: preserve its explicit date,
receipt timestamp, request ID, operation and shoe/candidate. Never reopen an old
receipt, run or task merely because it is in compressed conversation history.
Use fresh agent history for a new specialist task; reuse the saved current-task
session only for a genuinely linked continuation. A shoe clarification does not
make an already explicit date uncertain. Resolve a current candidate once and
retain its verified identity without treating identity as proof of use or approval.

John does not want routine reconfirmation of the resolver's shoe pick. A garbled
Alexa spelling alone is not a reason to ask him again. Use the current resolver's
usable shoe candidate for the genuinely requested operation under this standing
preference; ask only when there is no usable candidate or conflicting choices.
Do not silently equate a label such as `clarify` with an obligatory voice question:
inspect whether it represents a usable single candidate or genuinely unresolved
identity. Preserve the original date, operation and receipt; this preference does
not authorize unrelated writes, historical-task replay or invented approval.
“No need to verify the resolver” is about redundant user confirmation, not a ban
on verifying deployed code, configuration or actual persistence.

A confirmation must await its answer through the same originating
Echo → Alexa → HA → Hermes route. Notification TTS is not an answer window;
do not substitute Jarvis or a different microphone. Propagate native reprompts
for fast questions; for delayed questions, use the existing skill on the Echo
captured with the original query. Preserve that target/future across the answer,
not a new last_called lookup. Test the actual natural question (including
"did you mean ...?"), not only one idealized wording. Consume one bounded answer
before dispatch, restoring original request, question, profile and agent session;
unprompted, expired, superseded and repeated answers must not revive a task.
Keep configured deadlines and authorization checks; do not turn shoe clarification
into blanket write permission. Capture provenance separately for the original
request and the answer, particularly across a local-date boundary.

See `references/alexa-custom-skill-reprompt.md` for request isolation, same-route
continuity, cancellation/worker ownership and the physical verification gates.

When John says he answered but Alexa did not listen, accept his physical report.
“No answer reached Hermes” identifies an unobserved transport boundary; it does
not mean he failed to answer. Trace the latest request, actual complete question,
skill Launch, native Alexa response and incoming answer separately. A successful
Launch or `conversation.process` probe does not prove the Echo kept listening:
inspect the final Alexa response's reprompt and `shouldEndSession`, then verify
Yes/No intents in the deployed interaction model. Do not substitute another
regex patch or ask for repeated imports while that native capture boundary is
unverified. Keep investigation read-only until a specific cause is demonstrated;
never replay the run, manufacture approval or reopen expired pending state.

## Latest-attempt triage and intent handoff

When John says “again” or “just now,” check the newest live request and actual
response before explaining or changing anything. Give a concise account of what
entered, what returned, and the first unobserved boundary. Do not recycle a prior
resolver outcome, equate missing ingress with failure to answer, or announce a
fix based only on a running process or passing mocks. After repeated failures,
stop the patch/retest treadmill and inspect end-to-end request semantics and
configuration ownership instead of asking John for another blind voice attempt.

Preserve the originating intent's operation along with date/shoe slots. Check
reprompt forwarding on the actual entry intent, not only the generic query or
Launch path. If old request wording reappears after deployment, re-read live HA
configuration and compare it with the original/proposed snapshots before blaming
the agent or cloud. Exact restoration proves configuration drift, not its author.
Do not blindly reapply over a potentially deliberate rollback.

For scoped LogRunIntent repairs, Yes/No slot-validation traps, native-response
verification limits and deployment-drift checks, follow
`references/alexa-intent-handoff-and-config-drift.md`.

## Scoped activation discipline

When John says activate, finish the reviewed runtime installation, authorized
gateway restart and HA reconnect—not another planning or Git-metadata detour.
Activation does not authorize rewriting published commits. Verify author identity
before publishing; keep any later metadata cleanup separate from the runtime fix.
Do not restart unrelated profile gateways or replay a failed import as a test.

Use fail-fast deployment commands (`set -e` or a fully connected `&&` chain).
A newline after a failed install can still execute a restart: never count that as
activation. Validate installation before restarting, and report any premature
restart honestly. A divergent unrelated skill is not permission to replace it:
compare the specifically approved skill against its recorded installed hash,
back up it and the manifest, install only that reviewed skill, and update only
its manifest entry. Leave other skills and their manifest entries unchanged.
Do not claim whole-bundle verification when only the scoped artifact was verified.
If the approved skill itself has unrecorded changes, reconcile them first rather
than bypassing the divergence guard.

After restart, verify readiness, reload only the authorized HA Hermes entry, and
check the real HA response envelopes silently. Launch readiness may legitimately
include a reprompt for a new request; unprompted Yes/No must close without one.
Compare each response with its own contract, not a blanket no-reprompt assertion.
A loaded entry and working HA-to-Hermes response prove software connectivity,
not Amazon intent-model support or physical microphone capture. Keep that final
physical gate explicit without initiating unsolicited audio tests.

See `references/alexa-custom-skill-reprompt.md` for the activation verification ladder.

## Sportscoach Voice Request Provenance

For boundary-by-boundary investigation, automatic receipt IDs, signed Garmin
aliases, coaching enum contracts, and real-payload validation without DB writes,
follow `references/voice-provenance-and-downstream-validation.md`. Prove transport,
authorization, draft validity and persistence separately; after repairing one
boundary, check the remaining validation path before asking John to repeat a
physical voice attempt. A silent transport test is not a completed import or
physical microphone/speaker verification.

Voice recordings do not need user-supplied IDs. The canonical voice integration
client `plugins/voice_stack/sessions_api.py` archives each Sportscoach-bound
request before forwarding it, using a generated `voice:<uuid>` and a private
`$HERMES_HOME/voice/requests/<uuid>.json` receipt containing original text,
profile/session and UTC receipt time. The current input carries the receipt ID
and path; static transport instructions require Sportscoach to verify that
archive before using the ID for `coach task-confirm --source-message-id`.
A generated receipt is provenance, not authorization: preserve genuine exact-scope
user approval and the existing task deadline. Never backfill old tasks with a
new receipt or put metadata into user/run notes. Archival failure blocks forwarding.

For this transport failure, test at the Sessions API serialization boundary,
then use a silent read-only specialist request to prove receipt read-back.
No speaker playback or historical run mutation is needed. Install only the
verified client file when unrelated plugin files diverge; restart only the
explicitly authorized gateway hosting the bridge (usually default), not every
profile. Detailed source guidance: `/home/john/projects/hermes-voice-ha-integration.workspace/hermes-voice-ha-integration/docs/voice-request-provenance.md`.

## Source Code Locations

For an in-depth code walkthrough of how HA is wired internally (env auto-wiring,
platform adapter type, event flow), see `references/ha-internals.md`.

For debugging or extending the HA integration:

| Component | Path |
|-----------|------|
| HA tools | `tools/homeassistant_tool.py` |
| Platform enum | `gateway/config.py` line ~229 (`Platform.HOMEASSISTANT`) |
| Env auto-wiring | `gateway/config.py` lines ~1783-1792 |
| Webhook adapter | `gateway/platforms/webhook.py` (HA listed as webhook-type platform) |
| Toolset definition | `toolsets.py` (`homeassistant` entry) |
