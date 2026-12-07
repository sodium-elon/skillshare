# Minimal canonical deploy receipt repairs

## Scope and vertical TDD

Use an isolated sibling worktree and preserve the primary checkout. Do not write shared srv/, receipts or real env profiles during isolated verification; deployment tests use temporary Git repositories, fake pnpm/systemctl binaries and fixture-owned harmless processes. Preserve existing build/stage/promotion/one-restart/rollback cases. Authorized production activation is a separate phase.

First write ONE behavioral test proving canonical success leaves a stale/missing receipt. Watch RED, implement the minimal helper/hook, watch GREEN. Then repeat one security/failure behavior at a time. Do not batch speculative failing tests and implementations while calling it strict vertical TDD. Reserve calls/time for final gates; a later implementation or formatting edit is not covered by earlier GREEN. Explicitly label unfinished verification if interrupted.

## Provenance and failure invariants

- Capture clean Git source BEFORE build and recheck source plus HEAD BEFORE promotion. Post-build disk/HEAD must never retroactively label an old unproven build. Git status alone misses assume-unchanged edits and ignored inputs: compare bytes/type/executable mode with actual Git tree blobs. Inventory every declared source input and emitted artifact regular-file hash, plus symlink modes/targets. Do not quietly reduce full scope to obtain a pass.
- Freeze the verifier used after build so a build cannot replace its own proof checker. Regression targets: source mutation, a new clean commit created during build, verifier tampering, ignored/untracked inputs, external symlinks, missing/empty entry and unsupported filesystem types.
- Inventory full staged artifacts before promotion and compare again after restart; otherwise mutations during restart can be mislabeled as original build output.
- Require fresh successful build, promotion, restart and active native unit/process binding. PID/cwd is not proof of loaded code; retain appropriate independent activation/health evidence. Store only selected nonsecret process identity fields, never env contents or unfiltered process arguments.
- Successful restart is the rollback boundary. Later verification/archive/write errors must fail honestly while keeping new runtime files beneath the new process and old receipt bytes. Never issue a second restart. Preserve existing failure rollback before that boundary.
- Prepare a private same-directory receipt, archive the previous receipt byte-for-byte, and atomically rename only after validation/archive succeed. Reject symlink/nonregular receipt destinations before archival to avoid copying an external target into an archive. Test missing receipt, archival, write failure, inactive unit and byte-identical old receipts.

## Producer/consumer compatibility

Inspect actual historical schema keys and consumer code before implementing compatibility aliases. Relative-versus-absolute source-map keys, role roots, symlink semantics and required native process fields are contract details, not formatting choices. Test against the established historical shape instead of inventing matching producer/test expectations together. Keep structured manifests and compatibility maps identical in scope and values. Normalize paths only in explicitly role-qualified verifier output.

The verified Node executable and canonical launcher paths may be retained as the two permitted argv entries; do not record arbitrary arguments or env values. Validate the actual launch before recording those paths.

A deploy receipt does not inherit historical browser/HTTP/public-edge verification claims: exercise those independently and bind the separate proof to the exact receipt hash. Consumers must accept that separation without demanding fabricated producer observations. Verify native origin, proxy and public HTTP, a read-only database-backed browser path, and the complete JS/CSS scope actually linked by the public page against emitted bytes. Dynamic HTML hashes are observations, not immutable identities. Public verification from a VM/browser vantage is not proof of access from John's own network. Historical receipt archives retain their original bytes and scope.

## Recorded Git symlinks

Inspect the recorded commit's file modes before diagnosing hash drift. A Git mode 120000 blob contains link-target text, while a receipt may intentionally hash dereferenced file content. Resolve relative targets and link chains inside that same recorded Git tree; reject missing targets, cycles and escapes. Preserve original expected hashes. Add typed link/blob/target-resolution evidence rather than replacing expectations just to pass.

Prove the entire recorded source inventory and emitted artifact inventory. Maintain newer checkout changes separately as pending source work; a valid older build is not the same claim as release currency. Counts summarize full path/hash vectors; they never replace them.

## Large inputs

Full-source validation must not assume small blobs or default execFileSync stdout-buffer capacity. Include a multi-megabyte committed source regression. Options include streaming Git output or validating Git object IDs directly from disk bytes: obtain object algorithm via git rev-parse --show-object-format and hash the Git blob header (blob, space, byte length, NUL) followed by bytes. Receipt SHA-256 remains separate from Git object IDs. Exercise the final implementation, not just the preceding failing regression.

## Dependency isolation and permission semantics

For nondependency repairs only, when the user permits same-version installed-tree reuse, report that it is not a clean frozen-install reproducibility check. Avoid resolution, upgrades and install scripts during that limited reuse.

pnpm may validate dependencies and attempt an install even before pnpm exec. For versions supporting it, invocation-scoped pnpm_config_verify_deps_before_run=false prevents that automatic check. Confirm support in the installed version; do not persist a global/repository policy bypass or use it as dependency-change verification.

Whole node_modules symlinks can redirect caches into a donor tree; package-link facades can also resolve browser modules outside the intended Vite serving root. Do not assume either is a sound final browser-test setup merely because CLI checks pass. Prefer a fresh private frozen install with strict peer checks, install scripts disabled, an empty private store and matching browser revision. Keep the same store configuration on subsequent commands. Preserve replaced dependency directories outside the checkout; inspect manifest, lockfile and policy diffs after install.

When a user/network namespace maps the test user to root, permission-denial fixtures can behave differently because of capabilities. Enable loopback and then drop capabilities before running tests; do not weaken fixtures or application checks to make privileged execution pass. Where supported, a Linux pattern is:

```sh
unshare -Urn sh -c 'ip link set lo up && exec setpriv --bounding-set=-all --inh-caps=-all --ambient-caps=-all <test-command>'
```

Run tests/builds with a clean application environment, no real production profiles, loopback-only networking and private outputs. Separate setup effects from genuine regressions. Archive failed-run evidence separately from successful final-snapshot gates.

## Freeze review and close only proven incidents

Complete self-review, compatibility checks and formatting before dispatching independent review. Bind the verdict to the exact staged-diff SHA-256 and a recoverable report path. A changed snapshot invalidates the earlier verdict; obtain fresh review and affected gates. Do useful independent work while review runs, not continued edits to its frozen input or repeated successful test runs just to fill time. Agent review is not a GitHub APPROVED review; local gates are not hosted CI.

Read live monitor state again before closeout: another scheduled scan may already have resolved incidents. Preserve already-resolved records exactly. Prepare and review a dry-run proposal; revalidate complete proofs and compare-and-swap all original state/latest file hashes before applying. A changed baseline requires a newly prepared and reviewed proposal, not edited constants to bypass CAS.

A genuinely replaced build/activation can supersede an old contradictory receipt incident. Archive the entire original record, expectations and clocks; attach replacement authority and provenance. Do not claim the old receipt passed or fabricate an engine-supported success. Preserve unrelated project vectors, pending/source-only and unfinished work, not-due unresolved findings, and original pending-envelope hashes/incident associations. Do not invent emission/delivery acknowledgments. Per-file atomic renames are not a transaction across multiple report files.
