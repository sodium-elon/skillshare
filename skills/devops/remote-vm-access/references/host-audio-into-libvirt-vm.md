# Forward a Linux host microphone into a libvirt VM

Use this pattern when Hermes or another CLI application runs in a headless KVM/libvirt guest but must capture the hypervisor user's physical microphone without rebooting the VM.

## Diagnose before changing anything

1. In the guest, distinguish dependency, permission, and transport failures:
   - Import `sounddevice`; `OSError: PortAudio library not found` means install the OS PortAudio package (Ubuntu/Debian: `portaudio19-dev`) in addition to the Python `voice` extra.
   - Inspect `/dev/snd`, user groups, and `sounddevice.query_devices()`.
   - Record a short sample and compute frame count, peak, RMS, and nonzero samples. A visible virtual duplex device returning all-zero samples usually means its backend is not supplying input.
2. On the host, inspect PipeWire with `wpctl status`, identify the default source, and record a short sample with `pw-record --target <source-id>`. Verify nonzero signal before touching the VM.
3. Inspect `virsh dumpxml <domain>` and the QEMU command line. A guest HDA duplex device backed by `<audio type='spice'/>` gets microphone input from an attached SPICE client, not automatically from the host's default PipeWire source. With no SPICE client feeding it, silent capture is expected.

## No-reboot bridge: PipeWire-Pulse over the libvirt network

Prefer this when restarting the VM would disrupt services.

### Host

Install `pulseaudio-utils` so `pactl` can control `pipewire-pulse`. Prove the bridge transiently first:

```bash
pactl load-module module-native-protocol-tcp \
  listen=<libvirt-gateway-ip> port=4713 auth-ip-acl=<guest-ip>
```

Verify the listener and module, then from the guest test:

```bash
PULSE_SERVER=tcp:<libvirt-gateway-ip>:4713 pactl info
PULSE_SERVER=tcp:<libvirt-gateway-ip>:4713 pactl list short sources
```

Make it persistent with a host-user drop-in such as:

`~/.config/pipewire/pipewire-pulse.conf.d/99-guest-mic.conf`

```ini
pulse.cmd = [
    { cmd = "load-module" args = "module-native-protocol-tcp listen=<libvirt-gateway-ip> port=4713 auth-ip-acl=<guest-ip>" flags = [ ] }
]
```

Restart only `pipewire-pulse.service`, then verify the module and TCP listener reappear. This briefly interrupts host audio but does not reboot the VM.

Security: bind to the private libvirt gateway address, not `0.0.0.0`, and restrict `auth-ip-acl` to the one guest. Do not expose a physical microphone to the entire subnet for convenience.

### Guest

Install `pulseaudio-utils` and `libasound2-plugins`. Route ALSA's default device through the host so applications using PortAudio's default device need no custom environment:

`~/.asoundrc`

```ini
pcm.!default {
    type pulse
    server "tcp:<libvirt-gateway-ip>:4713"
}

ctl.!default {
    type pulse
    server "tcp:<libvirt-gateway-ip>:4713"
}
```

`pactl` does not read `.asoundrc`; use `PULSE_SERVER=... pactl ...` for Pulse diagnostics. `sounddevice`/PortAudio does use ALSA's configured default, so test it without `PULSE_SERVER` to validate the application's real path.

If direct guest ALSA access is still needed, add the login user to `audio`; a new login is normally required for supplementary-group membership. The Pulse bridge itself does not depend on guest access to `/dev/snd`.

## Keep the ACL durable

An exact guest-IP ACL is only durable if the DHCP address is stable. Inspect `virsh net-dhcp-leases` and reserve the current guest address by MAC with `virsh net-update ... add ip-dhcp-host --live --config`. Verify the `<host mac=... ip=.../>` entry in `virsh net-dumpxml`. This updates the running and persistent libvirt network without restarting it.

## End-to-end verification

Do not stop at `pactl info`. Exercise the application's actual recorder. For Hermes, instantiate `tools.voice_mode.create_audio_recorder()`, record several seconds, stop it, inspect the generated WAV (rate/channels/frames/peak/RMS/nonzero samples), then delete the fixture. Success means:

- the remote Pulse server names the host and physical default source;
- PortAudio sees a default input without an ad-hoc environment variable;
- the application's own WAV contains substantial nonzero signal;
- the host listener survives a `pipewire-pulse` restart;
- the guest IP reservation matches the ACL.

## Wake-word pipeline verification

Do not infer wake-word readiness from `pactl info`, an active Pulse source, or a passing unit test. Verify each boundary separately with the same model, sample rate, chunk size, threshold, and audio API used by the daemon:

1. Confirm the systemd service inherited its audio and wake-word environment with `systemctl --user show <service> --property=Environment`. An interactive shell does **not** inherit environment variables from a service drop-in; prefix shell diagnostics with the same `PULSE_SERVER=tcp:<gateway>:4713` value.
2. Capture a controlled phrase through the remote Pulse source, for example:
   `PULSE_SERVER=tcp:<gateway>:4713 timeout 5 parec --file-format=wav --rate=16000 --channels=1 /tmp/wake.wav`
3. Inspect WAV format, duration, RMS, and peak. This proves transport and gain, not detection.
4. Replay that exact WAV through the configured wake model in application-sized chunks and record the peak score. A strong score above threshold isolates failures away from the microphone/model pair.
5. Run the engine's real blocking `listen()` path for a bounded window while the user says the phrase. If offline scoring passes but live listening fails, investigate daemon lifecycle, input-device selection, stream contention, model-reset boundaries, and whether the listener thread remains active.
6. Check that the daemon loaded the installed plugin copy, not merely the development workspace. Compare installed/workspace checksums and inspect the running process environment before editing code.

For interactive testing, keep the user loop brutally small: one command, one spoken phrase, one observed result. Do not repeatedly ask the user to shout while the pipeline state is unknown.

## Alternative: native QEMU PipeWire audio

Modern libvirt supports `<audio type='pipewire' runtimeDir='/run/user/<uid>'>`, but changing a running domain's audio backend commonly requires a VM restart and careful QEMU-user access to the host user's PipeWire runtime. Prefer it for a planned maintenance window; prefer the TCP bridge when uninterrupted guest uptime matters.