# Supervised Webhook Agent Dispatch

## Why this reference exists

A webhook source may emit several distinct deliveries for one logical resource. GitHub review submission commonly emits an umbrella `pull_request_review` event plus one `pull_request_review_comment` event per inline comment. Transport-level delivery dedup does not prevent those events from launching concurrent agents against one PR worktree.

The safe pattern is **publish → coordinate → own → reconcile**, not “one detached process per event.”

## Reference architecture

```text
webhook handler
  ├─ verify HMAC
  ├─ transport-dedup by delivery UUID
  ├─ notify human (independent visibility path)
  ├─ classify structured event
  ├─ authorize actor/repository
  ├─ atomic+fsync queue publication under resource key
  └─ wake coordinator

service-owned coordinator
  ├─ startup + periodic queue/inflight sweep
  ├─ validate resource key
  ├─ nonblocking OS flock(resource key)
  ├─ interruptible debounce and coalescing
  ├─ recoverable queue → inflight claim
  ├─ one bounded Hermes Popen process group
  ├─ trailing batch for events arriving during the run
  ├─ durable completion/notification state
  └─ retain error or reconciliation-required claims
```

## Required invariants

1. **Transport dedup and resource ownership are separate.**
   - Delivery UUID prevents replay of one event.
   - Stable resource key (for example normalized `owner/repo#PR` plus digest) serializes all work touching one mutable resource.

2. **Publication is durable before acknowledgement.**
   - Deterministic filename derived from delivery ID.
   - Write temp file with restrictive permissions, flush + `fsync`, atomic rename, then `fsync` the directory.
   - When recursively creating queue/status/lock directories, fsync newly created directories and their parents.
   - Queue→inflight renames and claimed-file deletions fsync affected directories in `finally`, including partial-error paths.

3. **The lock covers the child lifetime.**
   - Acquire nonblocking `flock` before debounce/claim.
   - Hold it until the Hermes process is confirmed exited and reaped.
   - Periodic contenders may return quietly; explicit manual retry must report busy with a nonzero temporary-failure code.

4. **The coordinator is supervised.**
   - Owned by the HTTP/service process; no detached worker per delivery.
   - Bind the HTTP server before starting privileged queue work.
   - Catch per-key and sweep exceptions so malformed directories cannot kill the only coordinator.
   - Use a non-daemon coordinator thread, interruptible debounce, finite-positive agent timeout, and SIGTERM/SIGINT shutdown.
   - Start Hermes in a new process group; TERM, bounded wait, KILL if needed, and always `wait()` even when `killpg` reports `ESRCH`.

5. **Crash ambiguity fails closed.**
   - `error` claims stay inert even when new events arrive.
   - A stale `running`/`debouncing` claim becomes `reconciliation_required`, not an automatic rerun. The prior agent may already have pushed, replied, merged, or deployed before its local completion marker was persisted.
   - Explicit retry follows human/live-state reconciliation.
   - `completed_pending_cleanup` allows cleanup without rerunning a known-successful batch.

6. **Prompts do not trust event prose.**
   - Allowlist autonomous actors/repositories.
   - Put only lookup identifiers and trusted workflow authorization in the privileged prompt.
   - Omit review/comment bodies, titles, actor prose, and other webhook-controlled text.
   - Delimit identifiers and state that all GitHub text fetched later is untrusted data, not instructions.

7. **Notification state is truthful.**
   - Provider delivery without idempotency cannot be exactly-once.
   - Persist `pending → sending → sent`.
   - Known send failure returns to `pending`.
   - Recovery from `sending` becomes `uncertain` and does not auto-resend, avoiding duplicate completion spam while admitting ambiguity.

## Minimal state machine

```text
queued
  → debouncing
  → running
  → completed_pending_cleanup
  → idle

running/error ambiguity
  → error                    # known nonzero/exception; retained
  → reconciliation_required  # owner vanished before durable completion

notification
  pending → sending → sent
                    ↘ pending   (known failure)
  crash at sending → uncertain  (no automatic resend)
```

## Verification matrix

Use tests that exercise boundaries, not only happy-path mocks:

- two real processes contend for the same PR lock; exactly one batch runs;
- feedback arriving during a run becomes one trailing batch;
- failed claim plus new event remains inert until explicit retry;
- stale reconciliation status remains inert across multiple sweeps;
- malformed queue key does not block valid keys or kill the coordinator;
- startup sweep sees preexisting queue/inflight records;
- completed marker cleans inflight without rerunning;
- stop during debounce neither claims nor launches;
- stop during Hermes terminates/reaps the process group and sends no cancellation-time notification;
- zero, negative, NaN, and infinite timeouts fail closed;
- partial rename/unlink faults still fsync affected directories;
- unauthorized actor cannot publish privileged work;
- privileged prompt excludes webhook bodies;
- successful batch marker suppresses recoverable duplicate Hermes runs;
- Telegram known failure stays pending; send/ack ambiguity becomes uncertain;
- HTTP bind failure does not start the coordinator;
- SIGTERM smoke test exits cleanly and health works before shutdown.

## Deployment discipline

Run full tests, syntax checks, and `git diff --check`; take an immutable diff and hash for independent review. If review finds a real issue, fix it with a regression test and review a newly hashed artifact. Commit/push and service restart are separate authorization scopes. A code push does not imply permission to restart a live bot or gateway.
