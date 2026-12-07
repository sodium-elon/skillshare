# Deployment wrapper signal/restart safety

## Trigger and workflow

Use when repairing deployment wrappers with EXIT cleanup, staged promotion, service restart, and receipt emission. Read the full wrapper and fixture tests. Respect narrow file ownership and preserve unrelated staged work. Add the deterministic regression FIRST and run it RED before changing production code. Then run focused GREEN, repeat the boundary cases, and run the complete deployment fixture suite on final bytes. Never use real production builds, service actions or deployments for this regression.

## Deterministic reproduction

A restart call followed by `restarted=true` is not atomic. A trapped INT/TERM can exit after the external restart succeeds but before the flag assignment. EXIT cleanup then restores old artifacts beneath a newly running process.

In the existing disposable Git repository fixture, inject fake build and systemctl binaries through PATH. After validating promoted new output and recording the restart event, fake systemctl executes `kill -s TERM "$PPID"`, then returns success. Repeat with INT. A Node fake can equivalently signal the deploy-shell PID with `process.kill(parentPID, 'SIGTERM')`. Signal the deploy shell, not the runner. No timing sleeps are needed.

The expected RED assertion is `old runtime` where `new runtime` must remain, not merely a generic nonzero exit.

## Fix invariants

- Coordinate signal handling with explicit restart-status capture; do not allow errexit to bypass classification.
- While restart/status recording is in progress, remember pending interruption and conservatively inhibit rollback. Honor pending signal after status is captured and before receipt emission.
- Protect the status-recording edge inside the handler too: a signal may arrive after a failure-classification check but before leaving the critical section. A later pending-signal check alone can miss the no-rollback decision.
- Interrupted/uncertain client status cannot prove whether the service manager started a new invocation. Retain promoted files rather than restore old files beneath a possibly new process.
- Preserve ordinary, un-interrupted restart failure rollback. Never add a second restart or permanently ignore interruption.
- Signal coordination is not proof of bounded cancellation for a hung external command; verify timeout/cancellation separately when required.
- Incomplete interrupted receipt emission must leave old receipt bytes unchanged. No success announcement may appear.

## Regression matrix and assertions

1. TERM before successful fake restart return: exit 143; new runtime retained.
2. INT before successful fake restart return: exit 130; new runtime retained.
3. Each signal with a nonzero restart result: conservative no-rollback behavior.
4. Restart client self-terminates with TERM, without signaling the deploy shell: uncertain status, new output retained.
5. Ordinary restart failure (e.g. fixture exit 31 with no signal): old output restored, one restart only.

Assert exact runtime and asset bytes, absence of old-only markers, old receipt byte-identical, exactly one restart event, expected signal exit status, no deployed announcement, and stage cleanup. Run Bash/Node syntax checks and `git diff --check` alongside focused/full tests.

## Scope and proof

Capture before/after hashes of owned and unrelated files plus the staged diff, preserving the index exactly when requested. Write actual commands, exit codes, test counts, RED/GREEN logs and SHA-256 values into the assigned private evidence directory; do not overwrite shared gate logs. Do not stage, commit, push or deploy unless separately authorized.

Historical validation: the Saveatrip repair changed only `scripts/deploy.sh` and `scripts/deploy.test.mjs`. Two initial signal regressions failed, five expanded interruption regressions failed before the fix, focused coverage passed 6/6 afterward (including ordinary rollback), and full `pnpm test:deploy` passed 33/33. These are historical counts, not expected future constants.
