# Contextual authorization: live red/green evidence

## Choice admission and general-information routing

The recorded-turn admission boundary can use one Choice with general_information,
music, sportscoach, device_request, other_request, contextual_answer,
background_speech and unclear. General information belongs to the default Ria
Sunn agent; a clear question after wake capture need not repeat the assistant's
name. Preserve the existing probability floor unless separately evaluated and
approved. A selected label is admission, not automatic specialist dispatch:
retain DJ's original-WAV ownership and the existing coach transport.

Propagate an accepted general-information label with the same per-turn decision
through pipeline callback keyword filtering. Route it directly to the default
agent before device NLU or the music gate, otherwise a successful admission can
still be rejected downstream as ambiguous music. For the bounded worker, capture
the per-turn output dict in a default argument rather than a late-bound loop
closure; reject timed-out results and never reuse them. Contextual-answer labels
require both current context fields and the caller's unexpired deadline.

Log actual choice/probability and distinguish missing credentials, service errors
and invalid responses; a generic not_addressed_request event does not establish
a low model score. Replay live Jev without HA/TTS/dispatch or production events,
cover real failed questions plus background incidents and unprompted short
answers, then run isolated pipeline and direct-routing regressions. When live
__init__.py contains unrelated Alexa changes, construct a scoped candidate from
that installed file rather than overwrite it from a divergent repo. Test that
candidate, back up/hash the three runtime files, and restart only the explicitly
authorized owning gateway. Software probes do not prove physical audibility.

## Historical Noul method

A request-only Noul can reject valid short answers even when its true criteria mention contextual answers. Select a narrow contextual proposition in code when BOTH previous_request and previous_question are nonempty strings from an authorized, unexpired turn. Ask whether transcript directly answers the outstanding question; do not require a repeated command or assistant name. Keep freshness/deadline enforcement in the caller. Preserve the no-context question verbatim while repairing contextual behavior: even harmless rewording can shift a near-threshold verdict.

The observed implementation used ONE Noul per call, keeping the answer key addressed_request, jev-latest, timeout=5.0, max_retries=0 and threshold >=0.9. This is branch-specific prompting, not two dependent model calls or a threshold reduction. If the product also permits a fresh standalone command during an outstanding question, verify that separately: answer-only prompting does not establish this behavior.

For a source-file-only assignment with other workers owning tests:
1. Read existing tests and actual incident transcripts without editing them.
2. Build a scratch harness outside the repository that invokes authorize_request only. Wrap TypeSafeClient.system_one to record the REAL returned noul while retaining real transport; do not substitute fake responses.
3. Assert expected allow/deny decisions and use a nonzero exit on any mismatch. Capture exact input/context, raw probability and outcome. No mic, HA, TTS, dispatch or production events.
4. Run RED before editing. Make one prompt decomposition change, retaining the established conservative threshold.
5. Repeat the SAME live matrix after the final edit, preferably twice; include positive direct requests, incident speech both with/without context, and missing/partial-context short answers. Preserve intermediate failures honestly.
6. Run isolated existing gate tests after final changes. Report targeted pytest evidence as targeted, not a full-suite or deployed/physical verification claim. Do not touch other workers' files, commit, deploy or restart outside scope.

## Observed 2026-10-02 evidence (not universal calibration)

Source: plugins/voice_stack/request_gate.py in hermes-voice-ha-integration. The harness used jev-latest; resolved model version was not captured.

| Input and context | Original raw noul | Final run 1 / run 2 |
|---|---:|---:|
| Paris; What's the weather? / Which city? | .74 | .96 / .96 |
| Yes; Play TV4 / Do you want me to play TV4 on TV? | .79 | .96 / .96 |
| Dolly Parton; Play music / Which artist? | .71 | .93 / .93 |
| Turn on kitchen light; no context | .94 | .93 / .94 |
| Play some jazz music from2026; no context | .91 | .92 / .91 |
| CR/mail incident; no context | .03 | .03 / .03 |
| AI-working incident; no context | .04 | .04 / .04 |
| CR/mail incident; Play music / Which artist? | .09 | .09 / .08 |
| AI-working incident; Play TV4 / TV4 confirmation | .09 | .31 / .28 |
| Paris; no context | .08 | .07 / .08 |
| Yes; question only | .54 | .53 / .48 |
| Dolly Parton; previous request only | .24 | .26 / .30 |

Actual incident texts:
- "But now, when we were in here on CR, it was actually on mail, which is really..."
- "Yeah, you can see it. I think I got it. It's so crazy. I don't have any control anymore. The AI is working."

RED failed Paris/Yes/Dolly. Both final live matrices had zero failures across 12 cases. Existing authorization suite passed 28 tests; later fresh invocations also passed 28. No test files were edited and no deployment or physical voice behavior was verified.

An intermediate edit unnecessarily reworded the no-context branch: the jazz request scored .90 then .89, causing a failure at the unchanged .9 threshold. Restoring that branch's original instructions and criteria yielded the two final passing runs above. Lesson: minimize prompt blast radius, not lower the threshold or cherry-pick a passing run.
