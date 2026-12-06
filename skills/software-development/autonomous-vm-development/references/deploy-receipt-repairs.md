# Minimal canonical deploy receipt repairs

## Scope and vertical TDD

Use an isolated sibling worktree and preserve the primary checkout. Do not write shared srv/, receipts or real env profiles; all deployment tests use temporary Git repositories, fake pnpm/systemctl binaries and fixture-owned harmless processes. Preserve existing build/stage/promotion/one-restart/rollback cases.

First write ONE behavioral test proving canonical success leaves a stale/missing receipt. Watch RED, implement the minimal helper/hook, watch GREEN. Then repeat one security/failure behavior at a time. Do not batch speculative failing tests and implementations while calling it strict vertical TDD. Reserve calls/time for final gates; a later implementation or formatting edit is not covered by earlier GREEN. Explicitly label unfinished verification if interrupted.

## Provenance and failure invariants

- Capture clean Git source BEFORE build and recheck source plus HEAD BEFORE promotion. Post-build disk/HEAD must never retroactively label an old unproven build. Git status alone misses assume-unchanged edits and ignored inputs: compare bytes/type/executable mode with actual Git tree blobs. Inventory every declared source input and emitted artifact regular file hash, plus symlink modes/targets. Do not quietly reduce full scope to obtain a pass.
- Freeze the verifier used after build so a build cannot replace its own proof checker. Regression targets: source mutation, a new clean commit created during build, verifier tampering, ignored/untracked inputs, external symlinks, missing/empty entry and unsupported filesystem types.
- Inventory full staged artifacts before promotion and compare again after restart; otherwise mutations during restart can be mislabeled as original build output.
- Require fresh successful build, promotion, restart and active native unit/process binding. PID/cwd is not proof of loaded code; retain appropriate independent activation/health evidence. Store only selected nonsecret process identity fields, never env contents or unfiltered process arguments.
- Successful restart is the rollback boundary. Later verification/archive/write errors must fail honestly while keeping new runtime files beneath the new process and old receipt bytes. Never issue a second restart. Preserve existing failure rollback before that boundary.
- Prepare a private same-directory receipt, archive the previous receipt byte-for-byte, and atomically rename only after validation/archive succeed. Reject symlink/nonregular receipt destinations before archival to avoid copying an external target into an archive. Test missing receipt, archival, write failure, inactive unit and byte-identical old receipts.
- Inspect existing schema/consumers. A deploy receipt does not inherit historical browser/HTTP/public-edge verification claims: exercise those independently or state they are outside this new receipt's scope. Historical receipt archives retain their original bytes and scope.

## Large inputs

A regression with a 2 MiB committed source file exposed execFileSync Git cat-file stdout-buffer limits. Full-source validation must not assume small blobs. Options include streaming Git output or validating Git object IDs directly from disk bytes: obtain object algorithm via git rev-parse --show-object-format and hash the Git blob header (blob, space, byte length, NUL) followed by bytes. Receipt SHA-256 remains separate from Git object IDs. Include large-file regression coverage. The session's direct-object-hash replacement was written but NOT rerun before interruption; verify it rather than treating it as a tested implementation.

## Explicitly permitted read-only dependency reuse

For nondependency repairs only, when the user permits same-version installed-tree reuse, report that it is not a clean frozen-install reproducibility check. Avoid resolution, upgrades and install scripts.

pnpm may validate dependencies and attempt an install even before pnpm exec. For versions supporting it, invocation-scoped pnpm_config_verify_deps_before_run=false prevents that automatic check. Confirm support in the installed version; do not persist a global/repository policy bypass or use it for dependency-change verification. This setting enabled Biome formatting in the observed session without installation.

A whole node_modules symlink can direct Vite caches into the donor tree. Prefer a private physical node_modules facade linking same-version packages, with private cache directories, and inspect actual tool cache/output paths. Links alone do not prove all commands are read-only. Full lint/typecheck/Storybook gates and facade behavior were not completed in the observed session; verify them anew.
