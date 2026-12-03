# Cancellation-safe ownership of background workers

## Trigger and invariant

Use when an async request handler awaits a raw `concurrent.futures.Future` while owning a busy lock or single-flight slot. Cancelling the coroutine or timing out its asyncio wrapper does not necessarily stop a running thread or API-side mutation. Keep ownership tied to actual raw-worker completion, not caller lifetime.

`asyncio.CancelledError` bypasses `except Exception` in current Python. An outer unconditional release in `finally` can therefore admit a second mutation while the first still runs, and lose its completion notification.

## Deterministic behavioral RED

Exercise the actual handler, not only a delivery helper:

1. Inject a real test executor and fake worker coordinated by `started` and `finish` threading Events; mock external I/O.
2. Start the handler as an asyncio task. Await `started` with a bounded `asyncio.to_thread(event.wait, timeout)` before cancelling.
3. Cancel and assert `CancelledError` reaches the caller.
4. Before setting `finish`, call the handler with a second request. Assert busy response, only one agent invocation, lock still held, no release, no TTS.
5. Always set `finish` in test cleanup to avoid leaking a blocked worker, even when RED fails.
6. Await delivery and release Events separately: scheduling a delivery thread is not evidence that notification completed.
7. Assert exactly one completion at the mocked real TTS boundary, expected target, and exactly one release. Then submit a fresh request and assert admission and no duplicate notification.
8. Cover both generation-tagged new requests and plain one-shot confirmation answers if those select different callbacks.

Use Events instead of arbitrary sleeps. Bound every wait and shut down test executors after completion.

## Minimal GREEN

Reuse existing timeout/delivery helpers. Where applicable, catch `(asyncio.TimeoutError, asyncio.CancelledError)` together, set deferred-release ownership before registering the raw Future callback, register the existing generation-aware or plain delivery callback, and immediately re-raise cancellation before acknowledgment emission. The callback schedules the established completion policy and releases in its `finally`; the outer handler `finally` skips release after handoff.

Set the deferred flag BEFORE `add_done_callback`: a Future already completed at registration can invoke the callback immediately. Do not add a second release path or infer that `shield` itself provides cleanup. Preserve generation checks, question expiry, target resolution and specialist policy rather than bypassing them with direct TTS.

## Scope and evidence closeout

For a fix-ONLY request, inspect the initial staged/unstaged state and edit only authorized source/tests. A frozen existing index can establish that outside-scope staged files still match their baseline; do not reset or restage them. Write requested JSON with actual commands, exit codes, RED failure reason, GREEN/full results and computed SHA256 file manifest; verify JSON and all manifest hashes.

After writing closeout artifacts, run the final direct canonical test command if fresh evidence is required. Report its actual output, not merely an echoed success variable. If a later rerun is not reflected in an immutable earlier report, distinguish the later result in the final response rather than presenting the old timing as latest.

## Validated example (2026-10-08)

Alexa Assist handler `_handle_assist_query_with_llm`: cancellation after the blocked fake worker started originally allowed the next request to run normally. Both new-request and confirmation-answer variants failed their busy assertion before the fix. Sharing the existing timeout callback path with cancellation and re-raising it produced two passing regressions, 90 targeted passes and 493 full-suite passes. A final direct `python -m pytest -q` rerun passed all 493 after JSON artifact creation. No commit, push, restart, HA contact or physical audio was involved; mocked TTS verifies software delivery only.
