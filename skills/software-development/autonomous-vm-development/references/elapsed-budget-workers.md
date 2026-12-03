# Elapsed-budget gates for blocking SDK calls

## Trigger and root cause

Use when a synchronous SDK call gates authorization or another safety-sensitive dispatch and must return within an elapsed deadline. HTTP connect/read/write timeouts are not necessarily total elapsed limits: a trickling response can keep making progress while exceeding the gate's budget. In the voice authorization review, a nominal five-second SDK timeout reportedly returned after 5.7 seconds. That observation came from the reviewer; this session verified the fix with controlled evaluators, not a live HTTP reproduction.

## Minimal bounded worker pattern

1. Compute an absolute monotonic deadline at helper entry: start + min(requested budget, policy maximum). For contextual follow-ups, additionally cap it with the existing absolute wake deadline; never refresh that deadline.
2. Keep a single module-global worker reference protected by a nonblocking startup lock. Under the lock, deny if the previous worker is still alive; otherwise create and start exactly one daemon worker. Release the startup lock promptly.
3. Give each invocation its own default-deny result. The worker runs only the injected intent evaluator and catches evaluator exceptions. It receives text/context, never an action callback, HA dispatcher, or agent loop.
4. Join with only the remaining elapsed budget. Deny if the worker is still alive or the caller's monotonic deadline has expired, including equality. Accept only an explicit boolean True.
5. Do not free the slot on timeout. The worker reference must remain occupied until actual thread exit. Checking is_alive under the startup lock avoids the race where a worker releases a semaphore just before its thread actually exits.
6. Never consume a previous invocation's result. A timed-out worker can finish later, but its local result cannot authorize a new request.
7. Preserve the caller's existing authorization mock seam by passing that function into the helper. Keep the postauthorization deadline check immediately before dispatch.

A daemon is not cancellation: a forever-stuck SDK call intentionally makes subsequent gates deny until it exits. Do not substitute a new worker per timeout, a queue of pending requests, or an executor whose shutdown waits for hung work. Bounded waiting is subject to ordinary OS scheduling overhead; do not claim hard-real-time guarantees.

## Deterministic verification

- Stalled evaluator: use threading.Event to hold the evaluator, a small budget (e.g. 30 ms), and a generous outer assertion (e.g. under 500 ms). Release the event and join every test-created worker in finally.
- Timed-out worker still busy: a second gate denies and its evaluator is never called.
- Concurrent caller: wait for the first evaluator's entered event before issuing the second gate; prove only one evaluator ran.
- Late allow: release the timed-out evaluator returning True, join it, then invoke a fresh evaluator returning False; denial proves no result reuse. Also prove a later fresh True can succeed after actual exit.
- Exceptions: evaluator raises; gate denies; a subsequent call can use the slot after exit.
- Policy cap: use a controlled monotonic clock to simulate completion beyond the maximum even if the requested budget is larger.
- Follow-up cap: hold the evaluator and supply an absolute wake deadline much closer than the default gate budget; verify bounded denial and that deadline arguments do not leak into evaluator context.
- Integration: mock capture, STT, wake cue, events, speech/action callbacks, and the authorization seam. Assert the helper receives the original evaluator and wake deadline. Exercise the retained postauthorization check too.

Use a controlled clock for deadline arithmetic, events for actual blocking, and no real microphones, HA calls, logs, credentials, or network. Patching time.monotonic on Python's shared time module affects other imports too; isolate such patches per test and finish workers before fixture teardown.

## RED/GREEN and shared-worktree discipline

Write/run a failing behavioral regression before each production change. A missing-module failure establishes missing scaffolding, not evidence of the elapsed-time defect; require behavioral REDs such as a late allow being accepted or a follow-up consuming the full uncapped budget. Additional tests that already pass are coverage, not new RED/GREEN cycles—report that distinction honestly.

Respect explicit file ownership. Read other workers' files for context without modifying them; use targeted patches in shared files and do not overwrite their existing changes. Baseline Git status/diff before edits. A final diff against HEAD includes other workers' work, so attribute only your own changes. Run helper tests, relevant existing tests, and the full available offline suite; report real results, compilation and whitespace checks. No commits, deploys, or restarts when prohibited.
