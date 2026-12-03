# Voice authorization: real elapsed budgets and semantic regression

## Why an HTTP timeout is insufficient

An independent review exercised the installed TypeSafe SDK against a temporary
localhost HTTP server that periodically trickled a valid response. A call configured
with timeout=5.0 and retries disabled returned an allow after about 5.7 seconds.
This is evidence about I/O-timeout semantics, not a TypeSafe outage or a universal
SDK timing guarantee. Read timeout limits inactivity between reads; it need not
bound the whole authorization operation. On the mic thread, that distinction can
prevent return to wake acquisition.

## Minimal bounded-execution pattern

- Compute a monotonic deadline: now + the intent budget, capped by the remaining
  follow-up window. The conversation window starts at the detected wake, not reply.
- Keep one shared in-flight worker slot. Start an intent-only daemon worker only
  when the previous worker has actually exited. Protect check/start with a lock.
- Give each invocation its own result container. Wait/join only until its deadline.
- Allow only an on-time, completed, valid true judgment. Errors, expiry, busy slot,
  invalid verdicts, and thread-start failures deny. Late allows are never reused.
- The worker receives speech/context and evaluates intent only. It must never invoke
  the router, HA services, DJ, TTS, or an agent callback.
- Keep the pipeline's post-judgment expiry check: inference can exhaust the window.
- A thread timeout does not cancel the HTTP call. A permanently stuck worker occupies
  its sole slot and subsequent turns deny; report that limitation rather than claiming
  cancellation. Do not create a thread per request without an in-flight bound.

Use cancellation-capable transport if stronger recovery is required; do not add a
process supervisor merely to solve an ordinary bounded judgment unless justified.

## Safe verification

Run deterministic tests with release events and short budgets; avoid long blind sleeps.
Cover timely allow/deny, worker exception, timeout, late result never reused, busy
slot denying without a second worker, and follow-up budget clipped to wake expiry.
Release test workers in finally/fixture cleanup so one hung fixture cannot contaminate
later tests. A local trickle-server test can verify the actual SDK boundary without
external service credentials. Never involve physical capture, HA, speakers or live logs.

## Semantic matrix and observed lesson

The original request-only Noul question denied legitimate contextual answers despite
criteria mentioning them. Read-only live probes returned Paris 0.76, Yes 0.81, and
Dolly Parton 0.75 under a provisional 0.9 allow threshold. Asking whether speech
answers the authorized pending question yielded parent-verified 0.96, 0.97 and
0.93 respectively, while incident background conversation remained denied. These
are illustrative observed judgments, NOT calibration guarantees or durable scores.

A contextual-only question then rejected a clear new command during a music question.
The final policy therefore asks whether speech directly answers the pending question
OR makes a clear new addressed request. Parent replay allowed both Dolly Parton and
Turn on the kitchen light with music-question context while denying the incident's
unrelated conversation. Repeat this matrix after any prompt change; preserve the
no-context branch when repairing contextual semantics.

## Completion evidence

Targeted tests, live intent probes, build, full suite, independent review, merge,
installed-file equality, restarted process health and physical behavior are distinct
verification layers. Do not describe an unmerged/unrestarted branch as main running.
Subagent summaries are not release evidence: independently read the final files and
run the final gates after all workers finish. This reference records a reusable
technique, not a claim that the session's pending release was completed.
