# Addressed-request gate: distinguish intent from addressee evidence

## Diagnostic sequence

When a fresh Hey Jarvis request gets no reply, reconcile satellite detection → bridge receipt → voice wake → recording → heard transcript → authorization → routing → reply. A `discarded: not_addressed_request` event means the request stopped before HA/general-agent or specialist forwarding; do not diagnose downstream connectivity from this event.

Keep three signals distinct:
- `heard.confidence` is STT confidence, not Jev's probability.
- The gate's Noul is probability of its yes/no proposition, not transcription accuracy.
- A generic denial can represent below-threshold judgment, missing credential, API exception, budget expiration or occupied worker slot. Without raw diagnostics, the original cause is unknown.

Inspect installed `request_gate.py` and `authorization_budget.py`, not only repository code. Identify the exact state, prompt, threshold, error handling and time budget before proposing changes.

## Safe read-only replay technique

Replay the exact transcript through the installed gate with no microphone, HA calls, TTS, dispatch or production event writes. Avoid importing the whole plugin package if initialization may activate runtime behavior:
1. Load `request_gate.py` through `importlib.util.spec_from_file_location` under a synthetic package whose `music` object supplies only the real credential loader.
2. Obtain the loader without exposing keys; an AST-extracted `_load_api_key` function can run with its required `os` globals without importing music routing.
3. Temporarily wrap the real SDK's `TypeSafeClient.system_one` in the isolated process. Record returned model and raw Noul; record only exception type on errors. Keep real transport—no fabricated verdicts.
4. Call `authorize_request` with exact incident text and controlled contrasts. Print transcript, raw result and allow/deny. Never print credentials or raw exception bodies containing secrets.
5. Label results as fresh replay evidence, NOT recovered historical probabilities. This bypasses the caller's worker-budget seam, so it does not prove the original call avoided a busy slot or timeout.

## Observed replay, 2026-10-09

Installed gate used one Noul, `jev-latest` resolving to `jev-1.13.0`, and acceptance at >=0.9. It asked whether speech was addressed to the assistant, warned that a wake alone was insufficient, and supplied transcript plus optional previous request/question—but no wake provenance/timing.

| Transcript | Fresh Noul | Outcome |
|---|---:|---|
| What's the biggest city in Asia? | 0.84 | deny |
| Jarvis, what's the biggest city in Asia? | 0.96 | allow |
| Turn on kitchen light. | 0.94 | allow |
| Play some TV. Turn on France 2. | 0.86 | deny |

The original Asia question's live event had STT confidence 0.614 and `not_addressed_request`; its historical Noul was not logged. The explicit-addressee contrast supports an addressee-ambiguity hypothesis, not proof of Jev's internal reasoning or original transport success.

## Candidate design, not an implemented fix

A Choice can distinguish `new_request`, `contextual_answer`, `background_speech` and `unclear`, with clear, nonoverlapping criteria and genuine current-turn state. Supply fresh-wake versus follow-up provenance, elapsed time and authorized unexpired question context. Do not invent these fields or treat claimed wake detection as proof the user addressed the assistant.

Noul remains appropriate for one coherent yes/no proposition; more options are not automatically better. Choice probabilities compare alternatives; Choice confidence is not Noul probability or authorization. Evaluate candidate prompts against the same incident, ordinary commands, short contextual answers, unrelated conversation, narration, wake-only/noise and partial/expired context. Keep deadline enforcement in code and service failures distinct from semantic uncertainty.

Do not lower the threshold merely to pass a demonstration, require users to repeat the assistant name, add phrase-specific bypasses, or deploy/restart based on replay success. First capture raw model/decision/error/timing diagnostics, evaluate the proposed design read-only, then use normal scoped test/deployment/physical-verification gates.
