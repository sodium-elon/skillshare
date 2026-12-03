---
name: remote-vm-access
description: Diagnose and provide correct access paths for services running inside a remote VM behind NAT, SSH jump hosts, or loopback-only binds.
version: 1.0.0
created_by: agent
---

# Remote VM Access

Use this skill when helping John reach a web UI, API, dev server, dashboard, MCP endpoint, or filesystem path inside Palladium or another remote VM, especially when the service binds to `127.0.0.1`, the VM sits behind libvirt/KVM NAT, or access requires an SSH jump host. Also load it when John cannot see a `/home/john/...` path you supplied: distinguish the agent's VM from his local computer before troubleshooting the path itself.

## Core rule

Do not hand out hostnames or access commands until you know which machine will run the command and whether that machine can resolve/reach the target. A command that works from inside Palladium may fail from John's laptop. Verify or explicitly label the perspective.

## Fast workflow

1. Identify the service bind point inside the VM.
   - Check listener address and process with `ss -ltnp 'sport = :PORT'`.
   - Check health locally with `curl -sv --max-time 3 http://127.0.0.1:PORT/...`.
   - If the port is occupied, identify the owning process before telling the user to retry.

2. Separate three network perspectives.
   - Inside the VM: `127.0.0.1`, VM hostname, and VM NAT IP may work.
   - Jump host / hypervisor: libvirt NAT IPs like `192.168.122.x` may work.
   - User laptop: VM hostname and libvirt NAT IP usually do not work unless DNS/routing/SSH config says so.

3. For loopback-only services, prefer SSH forwarding over binding to `0.0.0.0`.
   - From the user laptop, use the actual SSH target or configured alias that the laptop can resolve.
   - If the VM is behind a jump host, use `ssh -J USER@JUMP -L LOCAL_PORT:127.0.0.1:REMOTE_PORT USER@VM_IP_OR_ALIAS`.
   - If only the jump host can reach the VM NAT IP, use that NAT IP as the final hop, not the VM hostname unless the laptop SSH config resolves it.

4. Avoid tunnel loops.
   - If `ss` shows `ssh` listening on the same local port on the VM, the user likely created a local forward on the wrong machine.
   - Example trap: running `ssh -L 9119:127.0.0.1:9119 john@palladium` from inside Palladium makes port 9119 point back into itself and yields `channel ... open failed` / empty replies.
   - Fix by killing the mistaken tunnel and starting the dashboard/service on a clean port, or by running the tunnel from the laptop.

5. Be concrete and perspective-labeled in the final answer.
   - Say `Run this on your laptop:` or `Run this on Palladium:`.
   - Label filesystem paths as carefully as network endpoints. Before telling John to open `/home/john/projects/...`, verify the path on Palladium and say explicitly that it is on the remote VM, not his local computer. If the work is pushed, lead with the reviewable GitHub URL rather than a VM-only pathname. A path existing in the agent's terminal is not evidence that John can see it in his local file browser.
   - Use real IPs or say `replace <tungsten-lan-ip>` when not known.
   - Do not assume `palladium` resolves on the laptop; John has corrected this before.

## Host/guest freezes and misleading “listening” logs

For crash questions, inspect the host and guest directly and distinguish the **failure window** from a later **manual recovery reboot**. When John confirms he forced a restart, update the diagnosis immediately: dirty filesystems and missing shutdown records can result from that recovery action; they do not establish power loss at the original failure time. Lead with the observed event and say plainly when its underlying cause remains unknown. Repeated “what was the problem?” calls for a shorter, clearer evidence-bound answer, not stronger speculative certainty.

When John asks to understand **this incident**, exhaust surviving retrospective evidence before pivoting to monitoring the next crash: separately written/rotated logs, other guest and hypervisor timelines, pre-incident changes, retained corrupted files and existing hardware-error records. An abrupt log cutoff is an observation, not a diagnosis. Prior same-version binary corruption can be compared bytewise with trusted repaired bytes to characterize single-bit patterns and file-page clustering; this may prioritize memory/data-path investigation but does not prove defective RAM, map a file page to a physical DIMM, or establish that corruption caused the freeze. Current package checksums and clean storage/error counters likewise cannot certify historical memory or rule out every hardware fault. Present the concrete lead and uncertainty plainly. An offline memory test is a separate, downtime-bearing diagnostic requiring explicit authorization—not a silently implied next step or another monitoring installation.

When asked for the last commands, distinguish timestamped command-execution evidence, successful scheduled jobs, and ordinary application log messages. Shell history without relevant timestamps cannot establish the last interactive command. Current systemd `ExecStart` values explain current job definitions, not necessarily historical arguments. The last log emitter is not automatically the culprit.

For wake/audio logs, distinguish **continuous local wake-word detection**, **an actual detection/notification**, and **post-wake command capture**. Inspect the exact logging statement and nearby detection events before interpreting “Streaming” as a user-triggered session. A scheduled detector reconnect may emit that message without anyone saying the wake phrase. A local connection log alone proves neither cloud transmission nor the absence of other audio consumers. Do not disable the detector, replay a wake or change microphone routing merely to explain historical logs.

Use `references/host-vm-crash-forensics.md` for read-only command attribution, failure/recovery chronology, crash-capture checks and mapped-executable evidence. Diagnostics do not authorize stress tests, firmware changes, panic/watchdog changes or service restarts.

## Host hardware and media services into a VM

Treat microphones, speakers, cameras, USB devices, and desktop-session sockets as another remote-service boundary: first prove the host device works, then identify the VM backend, then exercise the guest application's actual API. A virtual sound card existing in the guest does not prove that a host microphone feeds it.

For Linux audio specifically:

- Inspect both sides: PortAudio/ALSA in the guest, PipeWire/WirePlumber and the physical source on the host, plus the domain's libvirt audio XML.
- Recognize that a QEMU HDA duplex device backed by SPICE expects an attached SPICE client to supply microphone audio; all-zero capture without one is not a transcription problem.
- When VM uptime matters, prefer a narrowly ACLed PipeWire-Pulse TCP bridge over immediately rewriting libvirt audio and rebooting the domain.
- Persist the host listener, route the guest application's real default audio API through it, reserve the guest DHCP address if an exact-IP ACL is used, and verify after restarting only the audio service.
- Never declare success from device enumeration or `pactl info` alone. Record through the target application's recorder and inspect actual signal statistics.
- Trace wake provenance before tuning. In the observed topology, Tungsten's `wyoming-wake.service` scores audio; `wake-listener.service` → `notify-wake-palladium` → Palladium's `hermes-wake-bridge` (:10500) → Unix socket → `hermes-wake-wait` transports detections. A relay is not the scorer, and the gateway's local threshold may be unused by a command engine. Discover current units and configuration on the owning host. Distinguish detector false positives, queued/replayed notifications, follow-up captures and synthetic test events before assigning a cause. Measure genuine-wake and ambient performance before and after any threshold change; historical ~0.99 scores do not guarantee current recall. Persist authorized changes in the owning unit, reload/restart only that scope, verify process arguments AND physical detection. Never idle-disarm wake detection to fix an expired conversation: John requires `hey Jarvis` to remain armed; only follow-ups time out. Music-routing/capture evidence rules live in `music-artist-repair`.
- Treat clipping as a routing-quality failure, not proof of a healthy microphone: compare quiet and spoken RMS/peaks, clipped-sample counts, and wake-model scores before tuning thresholds. If remote Pulse access is restricted, change gain from the owning desktop session and preserve the original level for rollback.
- Debug capture, wake detection, and playback as separate boundaries. For playback, compare the TCP Pulse client's selected sink with WirePlumber's actual desktop default (`wpctl status`); HDMI/DisplayPort/Bluetooth outputs may differ from the analog sink exposed to a remote client. A successful player exit or nonzero sink-monitor recording proves software routing, not audibility.

See `references/host-audio-into-libvirt-vm.md` for the complete no-reboot bridge, security constraints, persistence files, and Hermes recorder verification. See `references/remote-audio-capture-and-playback-debugging.md` for bounded capture/model/listener tests and remote playback route isolation.

## Local image paths pasted through SSH

Treat a `/Users/...` screenshot path as Mac-local until proven otherwise, but **do not stop at that generic diagnosis**. John may already have a reverse-forwarded clipboard bridge. His correction “this worked yesterday” is a strong signal to inspect the existing transport before proposing a new uploader.

1. Check the exact path on the remote host. Its absence proves only that the pathname is local; it does **not** prove the image bytes are unavailable.
2. Inspect the live session and existing integration before declaring a transport limitation:
   - parent process chain (`ps`) for terminal managers/proxies such as Herdr;
   - SSH reverse-forward listeners (`ss -ltnp`);
   - user helpers/shims in `~/.local/bin` (`xclip`, `wl-paste`, clipboard resolvers);
   - config and logs for `clipaste`, clipboard, image, or forwarded-port references;
   - relevant prior sessions when the user says it worked before.
3. Probe the bridge end to end: clipboard type → image download → valid signature/dimensions → Hermes's own clipboard-save function. Analyze the fetched image when successful instead of continuing to argue from the missing Mac path.
4. Only when no bridge exists should you recommend `scp`, `sftp`, a Mac-side upload helper, URL, or messaging-platform upload.
5. Label every command by execution side. When interactive help is needed, give one command at a time.

See `references/remote-image-clipboard.md` for both the ordinary SSH failure mode and the Ghostty/clipaste reverse-forward verification and repair pattern.

## Hermes dashboard note

For Hermes dashboard specifically, load `hermes-agent` first for authoritative CLI/auth behavior. If non-loopback binding fails because dashboard auth is not configured, do not bypass it casually. Prefer a loopback dashboard plus SSH tunnel. Binding `--host 0.0.0.0 --insecure` is only for trusted networks and should not be the default recommendation.

## Reference files

- `references/host-vm-crash-forensics.md` — reconstruct host/guest crash timelines, distinguish service restarts from machine failures, and separate QCOW2 recovery fallout from root cause.
- `references/hermes-dashboard-palladium.md` — concrete transcript-derived pitfalls for Hermes dashboard access from Palladium through Tungsten.
- `references/remote-image-clipboard.md` — Mac-local image paths, reverse-forwarded clipboard bridges, and end-to-end verification.
- `references/host-audio-into-libvirt-vm.md` — securely bridge a Linux host microphone into a headless libvirt guest without rebooting it, then verify through Hermes's recorder.
- `references/remote-audio-capture-and-playback-debugging.md` — isolate microphone signal, wake-model scoring, live listener behavior, and mismatched remote Pulse versus desktop playback sinks.
