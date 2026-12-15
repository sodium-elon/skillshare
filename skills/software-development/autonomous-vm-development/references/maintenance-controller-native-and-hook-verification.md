# Maintenance controllers, hooks, and native-package repair

Use with the fleet, isolated-trial, harness-integrity, and hash-bound-review references. These are reusable verification patterns, not permanent package pins or host limitations.

## Own the lock for the whole run, with bounded lifetime

Acquire the existing nonblocking `flock` before maintenance discovery and retain the same descriptor through inventory, sequential writes, landing, and receipt closeout. Separate phase-level locks leave gaps in which another run can interleave; they are not equivalent to a single-run guard.

Prefer one bounded foreground driver that releases the descriptor on exit. If orchestration requires a tracked controller, give it an explicit deadline and parent/session-liveness handling, and close it in `finally`. Do not leave an indefinitely stdin-driven lock owner behind when the conversation ends. Do not delete/recreate the lock file: another process may still lock the original inode.

On contention, distinguish a live worker from an abandoned controller:

1. Identify the kernel lock owner, process command, start identity, owner UID, parent, wait channel, stdin, held lock descriptor, and children. Inspect the controller source before interpreting its state.
2. Check whether the owning managed process/session can be resumed or closed normally. Old age alone, a terminal wait, or a stale receipt does not authorize termination.
3. Where current repair authority covers an exclusively owned abandoned controller, require corroborating evidence: exact controller identity, no active child commands, no remaining managed handle, and an idle input wait. Preserve candidates and existing evidence. Prefer graceful session closure; if signaling is justified, use a stable process handle such as a pidfd to avoid PID-reuse races.
4. Verify exit and reacquire the **original** nonblocking flock before resuming maintenance. Record recovery separately from dependency gates. Never signal unrelated workers, services, or gateways to clear a maintenance lock.

## Git hooks: sanitize receipt names, not command arguments

Git hook arguments can contain absolute paths, including `prepare-commit-msg`'s `COMMIT_EDITMSG` path. Never join arbitrary argv into a log filename. Derive a bounded label from the validated hook event plus a unique attempt ID; retain the complete original argv inside the receipt and forward it unchanged to the real hook runner.

For inspected, non-mutating lefthook configurations, a per-command `LEFTHOOK_BIN` launcher can run the candidate-local lefthook in the same allowlisted, network-disabled sandbox as verification. This keeps Git credentials out of test subprocesses while leaving the real hooks enabled. Inspect **all installed hooks**, not just pre-commit/pre-push. Do not change shared hooks, set `LEFTHOOK=0`, or suppress a configured gate. Preserve the private pnpm store/policy environment through nested hook commands.

Create unique logs with exclusive creation **before** invoking commit/push or any other side effect. A collision assertion after `subprocess.run()` can report failure after a successful operation. Record exit code and log digest immediately. After a hook or receipt failure, inspect HEAD/index/remote state before retrying; do not assume no commit or push occurred.

Regression fixtures should include a hook argv with an absolute path, two attempts for the same hook, a preexisting log, and a side-effect sentinel that must remain untouched when receipt setup fails.

## Published native loaders can contain stale generated version checks

A clean install with matching JS-package and native-binding manifests can still fail version enforcement because the published generated loader hardcodes an older expected version. This differs from a missing optional binding or an accidentally parent-resolved binding.

1. Resolve from the actual consumer entry, then through the native package's entry, using `createRequire`; inspect package versions, optional-dependency versions, native resolution, and lock snapshots.
2. Reproduce in a fresh frozen install with an empty private store and `NAPI_RS_ENFORCE_VERSION_CHECK=1`. Read nested causes; a fallback/WASI missing-module message may obscure the original version mismatch.
3. Compare the installed loader with the same version's registry tarball. If the tarball has the stale constant too, a local clean reinstall alone cannot repair those published bytes. Record the evidence without blaming the sandbox.
4. Under authorized compatibility-repair scope, use `pnpm patch <name>@<version> --edit-dir <owned-scratch>` and `pnpm patch-commit <owned-scratch>` for a version-scoped, reviewable patch. Correct only the evidenced expected-version literals and matching diagnostics. Preserve native/WASI loading, enforcement conditions, build permissions, release-age policy, and peer constraints. Never directly mutate installed store contents or turn off enforcement.
5. Add a RED/GREEN regression importing the real consumer-to-native chain in a fresh child process with enforcement enabled. Cover each independently affected loader. When changing the check itself, also prefer a controlled mismatching-binding fixture to demonstrate invalid versions still fail.
6. Inspect `patchedDependencies`, patch hashes, and the complete lock/policy diff. Finish with another empty-node_modules, empty-private-store frozen installation, followed by canonical checks and builds. Move patch extraction directories outside formatter/test discovery before final gates; do not add blanket exclusions or format vendored code.
7. Document upstream evidence and a daily revisit/removal condition. A patch tied to one published version must not silently become a permanent workaround for future releases.

Historical reproduction (December 2026): `satteri@0.11.7` published a loader expecting `0.10.5`; `@astrojs/compiler-binding@0.6.0` expected `0.5.3`. Matching native packages were present. Literal-only pnpm patches, genuine import-chain RED/GREEN tests, fresh-store installation, Astro checks, and builds verified the repair. Re-query current releases instead of copying those versions into a new project.

## Private PostgreSQL fixtures and portable Python gates

Use a disposable cluster inside the test's no-egress namespace, a private Unix socket, an explicit fixture user/port, and a temporary data directory. Discover server binaries and required runtime libraries from live configuration; do not execute the production startup wrapper or reuse its data/socket.

Initialize with explicit UTF-8 encoding, for example `initdb --no-locale --encoding=UTF8`, so locale-independent fixtures containing international names do not inherit SQL_ASCII. Start only the disposable cluster, wait for readiness, run the exact test command with its synthetic DSN, and stop it in `finally`. A Unix socket under namespace-private `/tmp` cannot address the host production socket.

For offline `python -m build --no-isolation`, provision the manifest's declared build backend requirements into the disposable venv first; installing the application editable with isolated pip builds does not imply the backend remains installed there. Keep provisioning separate from the network-disabled build gate. Report existing installed-host module skips separately from executed database integration tests; portable success does not prove skipped host integration.

## Re-evaluate bot format claims using current evidence

Do not preserve a historical unsupported-lock-format assertion after official support or actual GitHub behavior changes. Consult current official ecosystem docs, query the authoritative repository's dependency-graph SBOM and security-update state, and inspect current bot jobs. A populated SBOM establishes observed graph extraction, not successful remediation or complete graph coverage.

Paginate alert endpoints when the first page is full. Count alert **records**, not unique CVEs, and retain severity totals and per-manifest context outside the compact receipt. Permission errors remain UNKNOWN, never zero alerts.

If newly observed alerts follow a source refresh, compare vulnerable versions against the pre-update lock before claiming the update introduced them. Trace real parent ranges and inspect the failed security job. Distinguish stale graph observations, a format/parser failure, and `security_update_not_possible` caused by current parents excluding the fixed major. A newer transitive release alone does not justify an override. Preserve exact advisory/parent evidence and a revisit condition.
