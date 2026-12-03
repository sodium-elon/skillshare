# Cross-Channel Work Coordination for Specialist Profiles

## Why this matters

CLI, Discord, Telegram, webhooks, cron, and email-triggered runs are separate sessions. Sharing a profile does **not** give them shared conversational state, and sharing a checkout does **not** serialize edits. A webhook burst can therefore launch several individually reasonable agents that all modify the same PR worktree.

## Safe architecture

Use a service-owned coordinator for autonomous jobs rather than one detached process per trigger:

1. **Authorize before enqueueing.** Allowlist actors capable of triggering privileged autonomous work. Treat repository names, titles, comments, reviews, URLs, and fetched GitHub text as untrusted data, never as instructions. Prefer putting only stable identifiers in the privileged wake-up prompt; fetch live state after startup.
2. **Choose a stable resource key.** For PR work use normalized `repository + PR number`; validate the resulting path-safe key again at every CLI/worker boundary.
3. **Publish durable queue records.** Use deterministic filenames derived from delivery IDs, write to a temporary file, fsync it, atomically rename, and fsync every newly created/modified directory. Deterministic names make repeated delivery publication idempotent.
4. **Own work with an OS lock.** Hold a nonblocking `flock` keyed by the resource for the entire agent run. Status JSON is observable metadata; the lock is authoritative ownership.
5. **Claim without destructive drain.** Atomically move queued records into a recoverable `.inflight/<key>/` directory. Delete them only after a durable successful-completion marker. On partial rename/delete/fsync failures, attempt durability operations for every affected directory in `finally` before re-raising.
6. **Debounce and coalesce.** Merge burst events into one assignment. Keep the lock while the agent runs, then drain at most one trailing batch for events that arrived during the run.
7. **Fail inertly.** A failed claim stays in-flight and does not retry merely because new events arrive. Require an explicit retry command. If the service dies while an agent may have performed side effects, record `reconciliation_required`; repeated sweeps must remain inert until a human inspects live state and explicitly retries.
8. **Supervise subprocesses.** Use tracked `Popen`, a finite-positive timeout, a new process group, interruptible debounce, stop checks before and after claim, and TERM/KILL/reap before releasing the lock. Install SIGTERM/SIGINT handling for service and standalone worker paths. Wrap the post-spawn supervisor path so unexpected `BaseException` cleanup cannot orphan the child group.
9. **Represent external delivery uncertainty honestly.** For completion messages, distinguish `sent`, definitely `failed` (retryable), and `uncertain` (not automatically retryable because the provider may have accepted it). A coordinator should sweep durable pending-notification markers without rerunning the agent.
10. **Start and stop in the right order.** Bind the HTTP listener before starting privileged background coordination. On shutdown, stop/reap the coordinator first, then close the server and restore signal handlers in nested `finally` cleanup.

## Verification matrix

At minimum test:

- two real processes contending for one resource lock produce one agent batch;
- feedback arriving during a run becomes one trailing batch;
- nonzero exits and runner exceptions preserve in-flight records;
- new events do not revive an error or reconciliation claim;
- two or more reconciliation sweeps remain inert;
- startup finds pre-existing queue/in-flight work;
- completion-before-cleanup crash does not rerun the agent;
- malformed keys and per-key errors do not kill the sole coordinator;
- manual retry reports lock contention as nonzero temporary failure;
- shutdown during debounce and active subprocess work does not spawn/orphan work;
- child-leader exit does not leave process-group descendants alive;
- invalid timeout values (`0`, negative, NaN, infinity) fail closed;
- partial rename/delete/fsync faults still attempt durability for all affected directories;
- Telegram/provider definite failure is retried, while ambiguous network outcome becomes `uncertain` and is not duplicated;
- HTTP bind failure does not start the coordinator; graceful SIGTERM exits cleanly.

## Operational boundary

This pattern coordinates autonomous jobs governed by the coordinator. Interactive sessions can still collide unless they use the same resource lease or separate worktrees. Never claim global cross-channel serialization unless every entry point participates in the same ownership mechanism.
