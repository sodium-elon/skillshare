# Re-decode lab — 2026-09 (hard mishearing: "Tove Lo and Stromae")

Empirical ground truth from a REAL dry run. User said **"play Tove Lo and
Stromae"** on a healthy mic. Whisper large-v3 systematically mangles Tove Lo;
this table is what every recovery strategy actually did on the SAME retained
WAV (`~/.hermes/voice_cache/tmpvj8wn2gs.wav.retained.wav`).

## Audio forensics (it is NOT quiet, it is NOT clipped)

- Duration 8.00s, 16 kHz mono
- RMS −19.7 dBFS  (conversational — healthy)
- peak −0.2 dB, **0 clipped samples** (0.00%), window peaks 0.72–0.98
- silence fraction 0.069 (sound throughout — speech, not gaps)

Conclusion: healthy audio. The failure is a genuine Whisper mishearing, not a
level/SNR problem. `HERMES_RECORD_GAIN` / gain tuning is NOT the lever here.

## Pass results (same WAV, large-v3, int8)

| config | conf | transcript |
|---|---|---|
| bare (generic prompt) | 0.32 | "Play to the loop and from live." |
| hotwords=[Tove Lo, Stromae] | 0.40 | "Play to the loop and Stromae." |
| **initial_prompt=[Tove Lo, Stromae.]** | 0.44 | **"Play Tove Lo, Stromae."** |
| initial_prompt mid10 pool | 0.54 | "Play to the loop and Stromae." |
| initial_prompt owner-vocab-only (15) | 0.59 | "Play to the loop and Stromae." |
| initial_prompt owner-vocab + per-slot (incl "To The Worms") | 0.62 | "To The Worms, Stromae." |
| 256-name dynamic pool (hotwords= only) | 0.00 | "play to the new hands from my" (worse) |

## Mechanic in one line

`initial_prompt` with a SMALL (~8) acoustically-targeted candidate set recovers
the names; the `hotwords` param alone is weak (lost Tove Lo even with the exact
name in it); broad lists (>~100) actively harm; auto-derived pools only recover
a hard mishearing when they happen to contain the exact truth AND no
acoustically-closer garble-lookalike steals the slot.

## The ceiling

Only the hindsight pool (answer known) recovered both names. No dynamically
derived pool (owner vocab, per-slot phonetic, top-popularity, or any
combination) reliably beat the "to the loop" mishearing on healthy audio. When
that's the situation: the safe decline (ask back) is CORRECT; do not keep
stacking prompt permutations. Next real levers, in order:
1. Source LEVEL — peak −0.2 dB is extremely hot; the skill's own clipping-sweep
   rule says back off ~20% (toward peak ~0.47). Durable, but on Palladium's
   Intel HDA `c6_00.6` card it may need host access.
2. A different STT pass (larger model / multiple passes + vote) — more latency.
3. Nothing — accept the safe decline as correct for a hard mishearing.

## Workflow lesson (the trap to avoid)

I repeatedly shipped "fixes" and said "ready" while the user's live acceptance
criterion (RECOVER the names) was still failing. A safe clarification is NOT
success when the user's stated goal is recovery. Verify the user's actual pass
criterion on the retained WAV BEFORE deploying/claiming done, then STOP and let
the user choose the next lever instead of guessing again.