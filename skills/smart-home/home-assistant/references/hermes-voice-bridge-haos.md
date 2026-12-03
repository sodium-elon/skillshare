# Hermes voice bridge with Home Assistant OS

Use this when Hermes runs in a VM and `rusty4444/hermes-voice-ha-integration` must bridge HA Assist, wake word, STT, and TTS.

## Architecture and reachability

The HA custom component connects outbound to the voice-stack WebSocket endpoint:

```text
Home Assistant -> http://<Hermes-reachable-host>:7860/api/hermes/ws
```

Do not assume HAOS can route into a libvirt NAT subnet. Test from the HA Terminal & SSH add-on:

```bash
curl -sS --max-time 5 -o /dev/null -w '%{http_code}\n' \
  http://<reachable-host>:7860/api/hermes/ws
```

A plain HTTP probe should return `400` complaining that a WebSocket Upgrade header is missing. `000`/timeout means routing is still broken.

When Hermes is behind libvirt NAT, expose only port 7860 on the virtualization host with systemd socket proxying:

```ini
# ~/.config/systemd/user/hermes-ha-proxy.socket
[Unit]
Description=Expose Hermes HA bridge port on LAN

[Socket]
ListenStream=<host-LAN-IP>:7860
NoDelay=true

[Install]
WantedBy=sockets.target
```

```ini
# ~/.config/systemd/user/hermes-ha-proxy.service
[Unit]
Description=Proxy HA traffic to Hermes VM
Requires=hermes-ha-proxy.socket
After=hermes-ha-proxy.socket

[Service]
ExecStart=/usr/lib/systemd/systemd-socket-proxyd <hermes-VM-IP>:7860
NoNewPrivileges=true
PrivateTmp=true
ProtectSystem=strict
ProtectHome=true
```

Enable with `systemctl --user daemon-reload && systemctl --user enable --now hermes-ha-proxy.socket`, then verify from HAOS.

## Terminal & SSH add-on authentication

The official HA Terminal & SSH add-on does not support password and key login simultaneously: setting a password disables key authentication. Use one quoted list item and leave password empty:

```yaml
authorized_keys:
  - "ssh-ed25519 <PUBLIC-KEY> user@hermes-vm"
password: ""
apks: []
server:
  tcp_forwarding: false
```

Save and restart only the add-on. Verify with `ssh -o BatchMode=yes root@<ha-ip> true`. Never expose or reuse a password shown in screenshots/chat.

## Install the HA custom component manually

Copy `custom_components/hermes/` to `/config/custom_components/hermes/` through the SSH add-on. Avoid copying `__pycache__` or stale files. Verify source and destination hashes for `manifest.json`, then run:

```bash
ha core check
```

Only restart HA Core after an explicit authorization. After restart, logs should show the expected custom-integration warning but no Hermes import/setup traceback.

Prefer authenticated API setup when `HASS_URL` and a Long-Lived Access Token are available; do not delegate avoidable config-flow forms to the user.

### Config-flow REST API

Home Assistant versions that return `unknown_command` for WebSocket `config_entries/flow/init` still expose the REST flow manager:

1. `POST /api/config/config_entries/flow` with `{"handler":"hermes","show_advanced_options":false}`.
2. Read `flow_id` from the returned form.
3. `POST /api/config/config_entries/flow/<flow_id>` with the exact schema and the LAN-reachable proxy URL—not the VM's private NAT address.
4. Verify via `GET /api/config/config_entries/entry`, printing only safe metadata (`entry_id`, domain, title, state).

Never print tokens or raw config-entry data. A password selector may reject an empty token even when server auth is optional. Do **not** enter literal `""`; HA stores those two quote characters as the token. Instead fix the schema or provision a dedicated high-entropy `HERMES_HA_WS_TOKEN` and submit it programmatically. Diagnose mismatches using only lengths and SHA-256 fingerprints.

For options flows:

1. `POST /api/config/config_entries/options/flow` with `{"handler":"<entry_id>"}`.
2. Submit each returned step to `/api/config/config_entries/options/flow/<flow_id>`.
3. Reload only the entry with `POST /api/config/config_entries/entry/<entry_id>/reload`.

Use options to align HA metadata with the actual STT model, TTS voice, wake engine/phrase, and media player.

### Reload-safe component setup

Static HTTP routes survive config-entry unloads. Registering the same route during remove/recreate or reload can fail with:

```text
RuntimeError: Added route will never be executed, method GET is already registered
```

Make resource registration idempotent with a `hass.data` marker and a regression test that invokes registration twice but observes one HTTP registration.

After setup, verify Hermes sensors, services, the conversation agent, and an established WebSocket connection. Then send a real authenticated `conversation.process` request through `conversation.hermes`; require HTTP 200, response speech, response type, and a conversation ID before calling the bridge complete.

## Hermes plugin installation pitfalls

Modern Hermes user plugins belong under `$HERMES_HOME/plugins/`. The upstream repository's installer may target `<hermes-source>/plugins`, causing the plugins to be classified as bundled and creating duplicate imports. Install to the user-plugin directory and remove only accidental duplicate copies from the source tree.

Enable `voice_stack` independently when Hermes's built-in Home Assistant tools already work; enabling the repository's `home_assistant` plugin can duplicate names such as `ha_get_state` and `ha_call_service`.

Known upstream gaps that must be verified against the checked-out revision:

- Continuous wake-word callback may return a canned acknowledgement instead of calling `ctx.llm`.
- Wake listening may not auto-start when the gateway loads.
- OpenWakeWord custom model paths may not propagate from configuration.
- OpenWakeWord model construction must pass `wakeword_models=[path]`, not a bare string.
- TFLite runtime wheels built against NumPy 1.x can fail under Hermes's NumPy 2.x; prefer the equivalent ONNX model rather than downgrading Hermes.
- Keep microphone ownership in one long-lived process. Auto-enable in the gateway only; do not also auto-enable every CLI.
- An LLM-only plugin callback is not a tool-capable agent loop. Prove device-control dispatch before claiming phrases such as “turn on TV” work.

## Wake-word calibration

A healthy audio stream does not prove detection:

1. Temporarily disable the production listener to prevent microphone contention.
2. Run a bounded detector that reports current and peak confidence.
3. Ask for the wake phrase alone several times, spaced apart.
4. Choose a threshold from measured peaks with a conservative margin; do not lower it blindly and invite false activations.
5. Re-enable production listening and verify it reacquires the audio stream.
6. Provide an audible cue after detection and before command recording so the user knows when to speak.
7. State plainly when wake detection and command capture are separate stages.

## Verification sequence

1. Model loads and a one-second listener timeout returns normally.
2. STT, TTS, and wake-word engines all report ready.
3. Pipeline starts, reports `listening: true`, and stops cleanly.
4. Gateway remains active with zero restart-loop count.
5. Gateway has an established audio connection to the host sound server.
6. Port 7860 listens and is reachable from HAOS.
7. HA Core config check passes and the component loads without traceback.
8. API-created config entry reaches `loaded`; no UI form is delegated when the HA token permits automation.
9. Hermes sensors, services, and `conversation.hermes` exist; bridge and WebSocket sensors are on.
10. A real `conversation.process` round trip returns HTTP 200 and expected speech.
11. No new Hermes exceptions appear after the successful setup timestamp.
