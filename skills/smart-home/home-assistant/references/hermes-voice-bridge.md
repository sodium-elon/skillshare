# Hermes Voice Bridge for Home Assistant OS

Use this reference when installing or debugging a third-party HA custom integration that connects Home Assistant Assist to a Hermes voice/WebSocket plugin.

## Preferred control plane

If `HASS_URL` and a Home Assistant Long-Lived Access Token are already configured, use the authenticated HA APIs for setup and verification. Do not delegate routine config-flow forms to the user.

Keep secrets out of output. Print only sanitized flow metadata, entry state, entity states, and high-entropy token hashes/lengths when comparing credentials.

## HAOS filesystem access

The official **Terminal & SSH** add-on uses either key authentication or password authentication, not both:

```yaml
authorized_keys:
  - "ssh-ed25519 AAAA... agent@host"
password: ""
apks: []
server:
  tcp_forwarding: false
```

After saving, restart only the SSH add-on and verify non-interactively:

```bash
ssh -o BatchMode=yes root@HA_HOST 'test -d /config'
```

Install a custom component under `/config/custom_components/<domain>/`, run `ha core check`, and restart Core only after validation. Compare a harmless file hash locally/remotely to prove the deployed artifact matches.

## Network topology

HAOS may be bridged onto the LAN while Hermes sits behind libvirt NAT. Test reachability from the HA SSH add-on itself. If HA cannot route to the Hermes guest, expose only the bridge port through the virtualization host.

A zero-dependency, socket-activated proxy is preferable to broad routing:

```ini
# ~/.config/systemd/user/hermes-ha-proxy.socket
[Socket]
ListenStream=LAN_HOST_IP:7860
NoDelay=true

[Install]
WantedBy=sockets.target
```

```ini
# ~/.config/systemd/user/hermes-ha-proxy.service
[Unit]
Requires=hermes-ha-proxy.socket
After=hermes-ha-proxy.socket

[Service]
ExecStart=/usr/lib/systemd/systemd-socket-proxyd HERMES_GUEST_IP:7860
NoNewPrivileges=true
PrivateTmp=true
ProtectSystem=strict
ProtectHome=true
```

Verify from HAOS. An HTTP 400 stating that a WebSocket Upgrade header is missing is positive evidence that TCP forwarding and the endpoint are reachable.

## Authenticated config-flow API

On HA versions where the WebSocket command `config_entries/flow/init` returns `unknown_command`, use the REST flow manager:

1. `POST /api/config/config_entries/flow`

```json
{"handler":"hermes","show_advanced_options":false}
```

2. Submit integration data to `POST /api/config/config_entries/flow/<flow_id>`.
3. Verify safe metadata with `GET /api/config/config_entries/entry`.

For options:

1. `POST /api/config/config_entries/options/flow` with `{"handler":"<entry_id>"}`.
2. Submit each returned step to `/api/config/config_entries/options/flow/<flow_id>`.
3. Reload only the entry using `POST /api/config/config_entries/entry/<entry_id>/reload`.

### Token pitfall

A password selector may require a non-empty token even if a README says it is optional. Entering `""` in the UI stores two literal quote characters, not an empty value. Prefer a dedicated, generated `HERMES_HA_WS_TOKEN` and submit the actual secret through the API.

When debugging HTTP 401:

- Prove the receiver rejects no token and accepts the configured token.
- Compare SHA-256 and length of the high-entropy secret in Hermes and HA storage; never print the secret.
- If the config entry contains the wrong token and has no reconfigure flow, delete only that entry and recreate it immediately.

## Reload-safe custom components

HTTP/static route registration must be idempotent across config-entry reloads and remove/recreate cycles. Guard one-time registration with a `hass.data` marker and add a regression test. Otherwise HA can raise:

```text
RuntimeError: Added route will never be executed, method GET is already registered
```

Run the full upstream suite after the fix, including packaging integrity tests when present.

## OpenWakeWord and host audio

For a microphone forwarded through PulseAudio/PipeWire over TCP:

- Export `PULSE_SERVER` in the long-running gateway service, not only an interactive shell.
- Verify PyAudio/OpenWakeWord against the exact forwarded device.
- Use a short confidence diagnostic before lowering thresholds. A real score above the configured threshold proves phrase, model, and transport.
- Prefer ONNX when a TFLite runtime was compiled against NumPy 1.x but the host application pins NumPy 2.x. Do not downgrade the host application merely to satisfy the detector runtime.
- Custom phrases require a trained model and a configurable model path. Confirm the integration actually propagates that path into OpenWakeWord.

Many wake pipelines detect the wake phrase first and only then begin command recording. Test in two stages: say the wake phrase, pause, then speak a harmless command. Combined phrases can lose the command during the transition.

## Capability verification

Do not infer full device control from a successful wake-word or LLM response. Verify whether the current plugin routes recognized text into:

1. the full Hermes agent/tool loop,
2. a bounded plugin LLM with no tools, or
3. a placeholder callback.

A bounded LLM response proves conversation only, not HA service execution. For control, use a supported agent dispatch surface or a narrowly structured intent layer that calls existing guarded HA tools.

Minimum live checks:

- Hermes gateway service active with zero restart loop.
- HA can reach the bridge endpoint.
- Authenticated WebSocket connection established.
- Config entry state is `loaded`.
- Gateway and WebSocket sensors are on.
- Conversation entity exists.
- `conversation.process` through the Hermes agent returns HTTP 200 and expected speech.
- Wake detector crosses threshold on a real spoken sample.
- Device-control claims are verified by a successful HA service call and state re-read.
