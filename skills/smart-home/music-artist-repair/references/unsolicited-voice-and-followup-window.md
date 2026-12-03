# Unsolicited voice work and bounded follow-up authorization

## Contract

John rejected requiring a fresh wake word on every turn. Follow-ups remain possible only within an absolute 60-second window from the initiating Hey Jarvis detection. A new wake starts a fresh window; replies, recordings and incidental conversation do not refresh it. Wake detection remains available after expiry. Work accepted before expiry can finish, but a late reply cannot reopen listening.

A temporal window is not request authorization. Before domain classification, HA calls or agent launch, reject ordinary conversation/noise/uncertain intent silently. Contextual short answers must be checked against the actual pending clarification, not treated as arbitrary authorized speech. Music-domain confidence, catalog matches and STT confidence do not establish that the user addressed the assistant.

## Evidence from the October 2026 incident

Read-only inspection of `~/.hermes/logs/voice_events.jsonl` showed this chain, timestamps explicitly UTC:

- 09:06:17: command wake engine reported `hey_jarvis`; user reported saying no wake words. The acoustic cause was not established.
- 09:06:43: captured transcript was ordinary conversation beginning “But now, when we were in here on CR…”, STT confidence 0.19.
- Music judgments changed from 0.28 to 0.6, followed by a DJ recording handoff. Installed `music_handoff.decide` used catalog hints in the ambiguous band. The actual returned hints were not inspected, so do not claim a specific artist caused the promotion.
- 09:09:05: DJ replied that the recording was conversation, not a music request, then asked “What did you want on?” Follow-up was armed.
- 09:09:17: automatic follow-up listening began without another wake event.
- Further ordinary conversation was routed to the general agent after `no_intent_match`; it produced an unsolicited reply.

This proves a downstream authorization/follow-up failure, not what sound fooled the upstream detector. Do not offer reassurance such as “I only act on your requests” when the trace contradicts it.

## Source seams to inspect, not assume permanently current

- `pipeline.py`: wake acquisition, `_follow_up_pending`, `_wait_before_follow_up`, recording duration, post-STT callback, `_response_requests_follow_up`, late-reply arming.
- `__init__.py`: `_route_voice_transcript`, music/nonmusic decisions, HA miss escalation and callback context.
- `music_handoff.py`: distinction between domain judgment and authorization; catalog hints must not manufacture a request.

The existing `HERMES_FOLLOW_UP_TIMEOUT` was a bounded follow-up recording duration, not a wake-anchored conversation deadline. Merely setting it to 60 does not implement this policy. A question mark in generated prose is not sufficient authority to reopen the microphone.

## Safe TDD matrix

Use a fake monotonic clock and isolated event/cache paths. Mock mic, HA, Alexa/TTS, catalog and inference network boundaries before exercising production routing code.

1. Ordinary-conversation regression from the incident: no HA/device calls, specialist/general agent runs, spoken answer or follow-up arming.
2. Clear initial requests still route; legitimate contextual clarification answers work inside the window.
3. Follow-up at the exact deadline is rejected; replies and captures never slide the deadline.
4. A long initial task completing after 60 seconds cannot arm follow-up.
5. A reply-settle delay crossing expiry cannot start capture or emit a follow-up cue.
6. Capture is bounded by remaining time; STT/authorization finishing after expiry cannot dispatch a follow-up task.
7. New wake establishes a new deadline and clears stale clarification context.
8. Wake listening remains enabled after expiry; no global idle shutdown.
9. Ambiguous/noise input and inference outage fail closed without becoming a general-agent fallback.

Keep domain judging separate from addressed-request authorization; do not add an artist/phrase-specific bypass tree. Verify real-wake and ambient evidence before changing detector sensitivity. Distinguish tested repo code from installed code, gateway activation and physical behavior; approval to implement is not automatically approval to deploy/restart.

## Implementation/testing lessons from the interrupted TDD pass

These are reusable checks, not claims that the feature is finished:

- Keep the gate above the callback that can launch HA/music/general-agent work. Denial must finalize the owned WAV in `finally` and must not trigger a spoken clarification that itself arms listening.
- Check `now >= deadline` before/after reply-settle delay, around capture, after STT, and immediately after authorization inference. A pre-inference check alone leaves an expiry race. Bound capture with the minimum of normal duration, optional recorder timeout, and remaining absolute lifetime; zero recorder timeout must not bypass the hard deadline.
- Test the pending question and previous authorized request passed to the gate, not just a generic `follow_up=True`. Clear them on new wake, expiry, denial, empty/silent response, failed speech, completion, cancellation, errors and subject change as appropriate. State-machine reset coverage is required even when the happy-path timing tests pass.
- Passing expiry tests means wake acquisition resumes. It does not establish concurrent wake detection while the synchronous loop is recording or answering; inspect the owning satellite/engine before claiming that stronger property.
- Existing hermetic fixtures intentionally remove inference credentials. A newly inserted fail-closed gate therefore changes unrelated legacy callback tests. Explicitly authorize synthetic turns only in those unrelated fixtures, then run their regression selection after every meaningful slice. Dedicated authorization tests must retain real gate code and fake only the SDK/transport. Do not add a blanket authorization fixture to the whole suite.
- Fake SDK responses validate request shape, probability policy and control flow—not whether Jev actually recognizes conversational speech. Verify representative semantics separately when within scope; a prompt-string assertion is only a policy construction test.
- Reject bool, numeric strings, NaN, infinity, out-of-range probabilities and missing/wrong answer fields. Noul has no separate confidence. A threshold such as 0.9 is provisional engineering policy, not validated calibration.
- Bound inference transport latency and retries. During this pass the installed Python SDK accepted `TypeSafeClient(timeout=5.0, retry=RetryPolicy(max_retries=0))`; re-check current docs/types before reusing. An absolute conversation deadline still needs its post-call check.
- Save actual RED/GREEN command output with the original exit status. Prefer one behavior slice per cycle, but batch independent reads and edits to preserve budget for regression integration, full hermetic suite, and final diff inspection.

The interrupted pass ended with 25 targeted tests passing and no full-suite run. That historical result did not prove legacy-test compatibility, live Jev semantics, comprehensive state resets, or deployment readiness. Honor task-specific feature-branch/no-commit/no-push/no-deploy/no-restart limits throughout follow-on work unless the user changes authorization.

## Tests-only integration recipe

A subsequent tests-only pass on `fix/voice-addressed-request-wake-window` reproduced eight legacy failures and completed the full suite (`396 passed in 7.43s`, exit 0). This is historical isolated-suite evidence, not a standing claim about the current branch, real Jev semantics, deployment or physical playback.

Reusable fixes and regression structure:

- Add a named non-autouse fixture such as `authorized_pipeline_lifecycle`, explicitly requested only by unrelated callback/audio-lifetime/confidence/timeout tests. It may fake `pipeline.authorize_request`, redirect `Path.home()` to `tmp_path`, and disable WAV retention. Do not put authorization in the shared new-test harness. Separate opt-in timing authorization from the fake-SDK fixture used by real-gate tests.
- Build an armed follow-up coherently: fake clock at 100, deadline 160, `_follow_up_pending=True`, turn count and `(previous_request, previous_question)` context. Patch reply/sleep paths as appropriate. A pending boolean alone now represents an expired/uninitialized window and will return to wake acquisition instead of testing follow-up capture.
- Cue tests should explicitly set `HERMES_WAKE_CUE_OUTPUT=local` when asserting ffplay arguments, while replacing subprocess execution. Otherwise inherited Alexa settings select a different branch; mocking ffplay alone does not isolate the intended cue path.
- Fresh-wake regression: seed an expired pending turn and stale context; have wake detection advance the clock to 200. Observe deadline 260, reset turn count, and no previous request/question in the fake SDK's authorization state before callback execution.
- Fixed-clock regression: advance fake speech completion by 20 seconds across three question replies. Assert every observed deadline remains 160 and the third reply at equality cannot arm another follow-up. Raise the synthetic turn cap above three so the test cannot pass merely because the maximum-turn limit was reached.
- Valid short-answer regression: initial request at confidence .9, authorized clarification question, then contextual `Paris` at .03 within the deadline. Assert .03 lies below the initial floor but above the follow-up floor, real-gate SDK state carries the actual question/request, both callbacks and fake speech run, and only one wake was needed. Fake SDK verdicts prove wiring, not semantic accuracy.
- Run the legacy regression selection after fixture repair, then new and affected tests together, then direct `python -m pytest -q -o 'addopts=' tests/`. Preserve actual output/exit status and review tracked plus untracked test changes. Existing unrelated production/WIP changes must remain untouched; do not attribute concurrent external changes to your edits.

This pass added coverage to already-present production behavior; the new tests passed on first execution. Report that honestly rather than claiming a test-first production implementation or inventing a RED result. The legacy fixture failures provided actual RED-to-GREEN integration evidence.
