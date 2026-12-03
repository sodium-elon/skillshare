# Split-host wake-chain diagnosis

## Topology (Palladium + Tungsten)

Wake-word detection does NOT run on the gateway host. It is split across two
machines:

- **Tungsten** (192.168.86.77, the "satellite"): owns the mic and the wake
  model. `wyoming-wake-onnx.py` listens on `tcp://127.0.0.1:10400`;
  `wake-listener.py` streams `parec` from the ALSA mic into it and, on a hit,
  runs `notify-wake-palladium`.
- **Palladium** (the VM where Hermes runs): `hermes-wake-bridge.service`
  (python, PID, owns TCP `0.0.0.0:10500` + unix sock `/run/user/1000/hermes-wake.sock`)
  receives the notification and hands it to the gateway's `CommandWWEngine`.

`notify-wake-palladium` connects to `192.168.122.153:10500` and sends
`hey_jarvis\n`. It is deliberately fire-and-forget.

## Timezone trap (this bit us)

Tungsten uses **CEST / UTC+2**; Palladium runs **UTC**. The SAME wake event
appears as:

- Tungsten journal: `Sep 22 01:20:26` (local +02)
- Palladium wake-bridge: `Sep 21 23:20:26` (UTC)

Both are the identical detection. When correlating logs across the two hosts,
always normalize to UTC; a "gap" can be nothing but the timezone offset.

## "hey jarvis stopped waking" after I restarted the gateway — wait

Symptom: user reports "hey jarvis isn't even waking up" right after you restarted
a gateway. Tempting (wrong) conclusion: the restart broke wake.

Correct diagnostic sequence:
1. The LAST satellite detection timestamp on Tungsten, e.g.
   `journalctl --user -u wake-listener -n 1`. If the last `Detected hey_jarvis`
   PREDATES your gateway restart, then wake went down on the satellite side,
   independent of anything you did on Palladium — your restart is not the cause.
2. Check the current connection: `ss -tnp | grep 10500` on Palladium. Zero
   established connections + no recent `Detection from satellite` lines in the
   bridge journal = the satellite stopped notifying (upstream break), not the
   gateway.
3. Check the satellite listener is even still streaming: the detector process
   `wake-listener.py` at 0% CPU with the onnx at only ~3% CPU is a stall smell;
   but first confirm via the watchdog result
   (`systemctl --user show wake-stack-watchdog.service -p Result`) which
   validates BYTE MOVEMENT over the socket, and by a manual
   `parec ... | wc -c` sample to prove the mic produces audio.

## The wake-stack-watchdog proves movement, not recognition

`wake-stack-watchdog.sh` samples the socket's byte counter over 5s and restarts
the listener if fewer than MIN_BYTES move. A healthy 16 kHz mono s16le stream
moves ~160 KB/5s. This catch a TOTAL stall (zero bytes) but NOT a model that is
still consuming audio while failing to *decide* the wake word. So: watchdog
passing + manual `parec` producing bytes + yet no `Detected hey_jarvis` logged
= the model/listener is receiving audio but not firing. That is the real break,
and it is on Tungsten (restart `wake-listener.service` THERE, or investigate the
model), NOT a gateway problem on Palladium.

## Rules

- Never restart `hermes-wake-bridge.service` for a routing/code change — the
  bridge must stay up for wake to work at all.
- Verify causal direction before claiming "I/restart broke X": correlate the
  failure's first occurrence (the last detection) against the action's
  timestamp. If the break predates the action, you did not cause it.
- A mic that streams bytes is not a mic that recognizes the wake word. Movement
  ≠ detection.