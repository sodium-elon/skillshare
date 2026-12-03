# Remote audio capture and playback debugging

Use this when a headless VM consumes a Linux desktop host's microphone or speakers through a PipeWire-Pulse TCP bridge.

## Principle

Treat capture, detection, and playback as separate boundaries. A working microphone does not prove wake detection; successful wake detection does not prove the cue reached the audible desktop sink. Do not infer end-to-end success from `pactl info`, device enumeration, or a subprocess exit code.

## Physical-presence and timing gate

Before interpreting a spoken capture, ask whether anyone is physically near the microphone. If the user is remote, silence in a correctly timed WAV is expected and cannot distinguish a dead microphone from an empty room. Do not infer a login dependency, codec failure, wrong source, or model failure from a test that had no local talker.

For chat-coordinated tests, start a long bounded recording before sending the instruction; otherwise the user may speak before the tool call begins. When nobody is present, a nearby controllable speaker can play the exact wake phrase as a synthetic acoustic probe. That validates the speaker-to-microphone-to-wake-event chain only. It does not replace human calibration, and a wake event followed by an empty follow-up recording is still a successful wake-path result.

## Capture path: prove signal, then model behavior

1. Confirm the guest reaches the host Pulse server and identify its default source:

   ```bash
   PULSE_SERVER=tcp:<host-gateway>:4713 pactl info
   PULSE_SERVER=tcp:<host-gateway>:4713 pactl list short sources
   ```

2. Record through the same remote Pulse path used by the application. Interactive shells may not inherit the systemd service's `PULSE_SERVER`, so set it explicitly:

   ```bash
   PULSE_SERVER=tcp:<host-gateway>:4713 timeout 5 \
     parec --file-format=wav --rate=16000 --channels=1 /tmp/wake-sample.wav
   ```

3. Inspect duration, RMS, and peak. Strong nonzero audio rules out routing/mute failures but not clipping.

4. Feed the captured sample through the exact wake model, inference backend, chunk size, and threshold used in production. Record the peak score. This separates bad audio/model mismatch from orchestration problems.

5. Run the real listener class directly for a bounded human-in-the-loop test. If offline scoring and the direct live listener both pass, investigate the long-running host's plugin copy, environment, auto-enable path, thread state, and logs rather than lowering thresholds blindly.

6. Verify installed and workspace plugin copies with checksums when the gateway loads from a profile plugin directory rather than the development checkout.

## Input gain and threshold calibration

Wake-word failure can persist even when the correct physical source is active and signal is strongly nonzero. Excessive microphone gain clips speech, raises the ambient model score, and destroys the separation needed for a safe threshold.

1. Measure raw capture statistics in silence and during a spoken phrase using the application's actual format (commonly mono signed 16-bit PCM at 16 kHz). Record peak, RMS, clipped-sample count, and model-score maximum. Do not equate “loud” with “good.”
2. Inspect the host source's current and base volumes. A source may report less than 100% while still applying enormous gain above its hardware base level. Hundreds of `±32767/32768` samples or quiet-room RMS near half full-scale indicate clipping, not healthy sensitivity.
3. Compare guest and host captures. Similar statistics on both sides exonerate the TCP bridge and point to host gain/source configuration.
4. Calibrate gain before threshold. Lower input gain until silence has no clipping and a modest RMS, then measure ambient and human-spoken wake scores again. Choose a threshold only when there is defensible separation between the two distributions; never lower it from one failed phrase score alone.
5. Preserve the original host input volume and treat changes as reversible because they affect desktop applications as well as the VM. Obtain authorization before changing it when the user is present.
6. A PipeWire-Pulse TCP client may have `pipewire.client.access = "restricted"`: capture can work while `pactl set-source-volume` returns `Access denied`. Apply the volume change in the owning desktop session instead, for example over SSH with `XDG_RUNTIME_DIR=/run/user/$(id -u) pactl ...`, then remeasure from the guest.
7. Synthetic TTS through HDMI is not a substitute for a human phrase test. Echo cancellation, physical separation, or the selected output endpoint may prevent the internal mic from hearing it. Label synthetic loopback as secondary evidence only.

### Reversible A/B confirmation discipline

When clipping is the leading hypothesis, confirm causality instead of stopping at a loud waveform:

1. Preserve the exact original Pulse source volume and ALSA Capture/Boost values before touching anything.
2. Coordinate a bounded human test: capture the same phrase several times at the original setting, then at one temporarily reduced setting through the exact production source, sample rate, channels, and sample format.
3. For both captures, compute RMS, peak, clipped fraction, and score every production-sized frame through the exact deployed model, inference backend, VAD threshold, and detection threshold.
4. Interpret the result narrowly:
   - clipping falls and wake score crosses threshold: gain causality is confirmed;
   - clipping falls but both model scores remain zero: only the clipping diagnosis is confirmed. Next prove that intelligible speech is present by listening/transcribing the preserved files, then inspect wrong-source, too-low-gain, VAD, or model/config hypotheses;
   - the phrase is absent from both recordings: fix source selection or human-test timing before touching thresholds.
5. Restore the original gain immediately after the second capture, **before** file transfer, transcription, or any optional analysis that could block on approval or network access. Read back Pulse and ALSA values to prove restoration.
6. Keep both recordings until the comparison is resolved. If a later copy/transcription action is denied or times out, stop honestly; never upgrade “clipping proven” into “wake failure cause proven.”

For live services, distinguish configured environment from process environment. `systemctl --user show ... -p Environment` reports what the manager will apply; `/proc/<pid>/environ` reports what the running process actually inherited. Use exact variable names in filters (`PULSE_SERVER`, not a regex that only matches `PULSE=`), and correct any mistaken inference immediately.

## Playback path: prove route, not merely acceptance

A player can exit zero while sending audio to the guest's nonexistent ALSA device or to a host sink the user is not listening to.

1. Inspect both views:

   ```bash
   PULSE_SERVER=tcp:<host-gateway>:4713 pactl get-default-sink
   PULSE_SERVER=tcp:<host-gateway>:4713 pactl list sinks
   ssh <host> 'XDG_RUNTIME_DIR=/run/user/$(id -u) wpctl status'
   ```

2. Do not assume the Pulse TCP client's default matches WirePlumber's active desktop default. Desktop output may be HDMI, DisplayPort, Bluetooth, or a monitor while the remote stream lands on built-in analog speakers. Sinks can also appear dynamically after a profile activates.

3. During a long test tone, inspect live sink inputs and record the sink monitor. A healthy monitor recording proves the stream reached PipeWire's software sink, not that the physical device emitted sound:

   ```bash
   PULSE_SERVER=tcp:<host-gateway>:4713 pactl list short sink-inputs
   PULSE_SERVER=tcp:<host-gateway>:4713 parec \
     --device=<sink>.monitor --file-format=wav /tmp/monitor.wav
   ```

4. Prefer a Pulse-native playback path for remote cues. `ffplay` may select local ALSA despite `PULSE_SERVER`; if it must be used, force SDL's Pulse backend:

   ```bash
   PULSE_SERVER=tcp:<host-gateway>:4713 SDL_AUDIODRIVER=pulseaudio \
     ffplay -nodisp -autoexit -f lavfi -i 'sine=frequency=880:duration=1'
   ```

   Alternatively generate a WAV and use `paplay` with explicit `PULSE_SERVER`.

5. Distinguish the **configured preferred sink** from the **effective live default**. `wpctl status` may retain an HDMI device under `Settings → Default Configured Devices` after a sleeping display makes that sink disappear from the live `Sinks` graph. In that state, `pactl get-default-sink` can report an analog fallback. Verify all three views before saying playback “targets HDMI”:
   - the application's running-process environment (`PULSE_SERVER`, not merely the unit-file setting);
   - `wpctl status` for the configured default and currently available sinks;
   - `pactl get-default-sink` plus `pactl list short sinks` against the same Pulse server the application uses.

   If the configured HDMI sink is absent and Pulse reports analog, describe it precisely: HDMI is the preferred target, but current playback is dynamically falling back to analog. A `SUSPENDED` sink usually means idle; it does not by itself prove that a display or speaker is asleep.

6. Compare the effective sink with what the user means by “Ubuntu desktop audio.” Ask which physical endpoint is intended only after collecting route evidence; built-in speakers and an HDMI monitor are different sinks even on the same desktop.

7. If PipeWire's monitor contains the tone but the endpoint is silent, inspect host-side `wpctl`, card profiles/ports, and ALSA mixer controls. A direct `speaker-test` can be misleading when PipeWire owns the device; preserve and read its stderr/stdout rather than treating timeout or exit zero as audible proof.

## Hermes wake-word cue pitfall

For a gateway in a VM, an audible wake cue must use the same explicitly configured remote playback route as the rest of the voice stack. A best-effort `ffplay` subprocess with captured output and `check=False` is not verification: it can fail silently or play into the wrong sink. Test the cue independently, then test wake detection independently, then test the combined gateway path.
