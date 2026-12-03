# Multi-Channel Worktree Concurrency

Use this reference when a specialized Hermes profile appears to be doing overlapping work through Discord, Telegram, CLI, webhooks, cron, or delegated agents.

## Diagnostic evidence

Treat every channel and one-shot `hermes ... chat -q` invocation as an independent session, not one shared mind.

1. Inspect the target profile's canonical `state.db` read-only.
   - List recent `discord`, `telegram`, and `cli` sessions by `MAX(messages.timestamp)`, not session creation time.
   - Search first user messages for webhook/event prompts and inspect final answers/tool calls.
   - Inspect `async_delegations` separately; completed review subagents are not active editors.
2. Inspect `processes.json` and `/proc`.
   - Attribute background servers/watchers to their `session_key` and channel.
   - Distinguish an old Vite/LSP process from an active coding agent.
3. Inspect the exact Git worktree.
   - `git status --short --branch`, worktree list, recent commits, and file mtimes.
   - Correlate edits with session timestamps before claiming a channel is still working.
4. Inspect the event dispatcher source.
   - A `ThreadingHTTPServer` plus one detached `Popen` per delivery is a fan-out hazard.
   - Delivery-ID dedupe prevents HTTP replay only; it does not dedupe one logical PR review emitted as an umbrella review plus per-comment events.

## Durable repair pattern

Fix coordination in code, not with persona prose:

- Key ownership semantically (for example `repository + PR number`), not by delivery UUID.
- Keep one supervised coordinator owned by the long-running service; HTTP threads only enqueue and wake it.
- Atomically write and `fsync` queue records with deterministic filenames derived from delivery IDs. When queue/status/lock directories are created, `fsync` each new directory and its parent; also `fsync` both sides of queue-to-in-flight renames and post-success deletions.
- Use a path-safe key and a nonblocking per-key OS file lock as authoritative ownership.
- Debounce bursts, coalesce one logical PR assignment, and drain one trailing batch for arrivals during execution.
- Move records to durable in-flight state; preserve failures and expose explicit retry rather than tight-looping.
  - Once a key is in `error`, newer queued events must not implicitly retry the failed claim. Keep both inert until explicit retry.
  - Explicit retry may then reconcile the failed claim plus newer queued events as one live-source batch.
  - If retry cannot acquire the nonblocking ownership lock, return a nonzero temporary-failure code; do not report success.
- Sweep queued/in-flight state at startup and periodically.
  - A prior `running`/`debouncing` owner may have completed external side effects before dying. Mark that claim `reconciliation_required`; never rerun it automatically. Inspect live GitHub and the worktree before explicit retry.
  - Validate every discovered directory key before using it in paths.
  - Catch failures per key and around the outer sweep; record them under a path-safe hash and continue so one malformed directory or filesystem error cannot kill the sole coordinator thread.
- Construct/bind the HTTP server before starting the privileged coordinator. Install graceful SIGTERM/SIGINT shutdown, then put coordinator start, serving, coordinator stop, and server close under lifecycle-safe `try/finally` boundaries.
- Run Hermes as a tracked process group, not an uncancellable detached child. Use a bounded timeout; on shutdown send TERM, escalate to KILL if necessary, reap the child, and only then release the PR lock. Keep the coordinator thread non-daemon and fail shutdown if it cannot stop cleanly.
- Persist a successful batch marker before cleanup so a cleanup crash does not rerun the agent. If the service dies before that durable boundary, require reconciliation rather than pretending local markers can make external GitHub/deployment side effects transactional.
- Track completion delivery explicitly: `pending -> sending -> sent`; a known Telegram failure returns to `pending`, while a crash in the send/ack window becomes `uncertain` and is not automatically duplicated.
- Maintain truthful observational status (`debouncing`, `running`, `error`, `reconciliation_required`, `completed_pending_cleanup`, `idle`); status is not ownership.
- Allow privileged autonomous runs only from explicit actors/repositories.
- Omit webhook-controlled bodies from privileged prompts. Pass only lookup identifiers in a clearly delimited untrusted-data block and require live-source inspection.

## Regression matrix

Require deterministic tests for:

- empty umbrella review suppression;
- unauthorized actor rejection;
- prompt body omission/untrusted labeling;
- deterministic duplicate enqueue;
- two real processes contending on the same file lock and producing exactly one agent batch;
- feedback arriving during execution becoming one trailing batch;
- failed claim retention, inertia when newer events queue, and explicit retry;
- manual retry returning temporary failure under lock contention;
- exceptions producing `error` status without deleting in-flight data;
- invalid-key/per-key errors not blocking valid work, and an outer sweep exception not killing the coordinator thread;
- HTTP bind failure proving the coordinator never starts without its owning service;
- startup processing of queued work, while crash-left active claims become `reconciliation_required` and remain in-flight;
- process-group timeout/cancellation, child reap, non-daemon coordinator stop, and graceful SIGTERM service exit;
- successful completion cleanup without agent rerun;
- successful batch marker suppressing duplicate agent invocation;
- Telegram failure remaining `pending`, successful retry becoming `sent`, and send/ack ambiguity becoming `uncertain` rather than automatically duplicating;
- syntax checks, full suite, alternate-port health smoke test, and immutable-diff independent review.

## Deployment boundary

A tested patch is not live until the owning service reloads it. Record the old PID and health first. Ask for explicit deployment scope, distinguishing the webhook/notifier service from the Hermes profile gateway. Commit/push and service restart are separate authorizations; verify only the actions authorized.