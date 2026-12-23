# Bounded maintenance and exact snapshot verification

Use for fleet dependency maintenance and large compatibility migrations. This extends the [maintenance harness integrity guidance](dependency-maintenance-harness-integrity.md) and [bounded decoder RED fixtures and immutable evidence](bounded-decoder-review-fixes.md); it does not grant release or runtime authority.

## Complete inventory without exhausting closeout capacity

- Finish read-only manifest/lock-owner inventory and registry checks before sequential candidate writes. Keep an explicit per-project status, including UNKNOWN and unchecked; one successful candidate is not fleet completion.
- Batch independent reads and group related deterministic gates into bounded, logged commands. Reserve execution capacity for final-snapshot gates, independent review, remote readback, primary reconciliation, receipt validation, and stopping owned workers/releasing the run lock.
- Checkpoint evidence after each completed stage. Distinguish checked, resolved, verified, reviewed, committed, remotely landed, and primary-reconciled states. Persist exact commands, exit codes, hashes and paths, rather than relying on conversation recollection.
- If execution is interrupted or limited, stop claiming progress at the last verified state. State which final-snapshot gates/reviews remain pending, even when an earlier snapshot passed. Do not promise that background work will be completed after the final response.
- Before normal closeout, account for every owned background process and delegation. A final report is not evidence that a worker stopped. If further tool use is explicitly forbidden, report outstanding work honestly instead of claiming cleanup or completion.

## Snapshot identity includes deletions and file modes

A digest loop that reads every changed path fails on legitimate deletions and can accidentally dereference symlinks. Use an explicit representation:

| Working-tree object | Review representation | Required index proof |
| --- | --- | --- |
| Regular file | SHA-256 of exact file bytes | Staged blob has the same digest and expected regular/executable mode |
| Symlink | SHA-256 of the link target's encoded bytes, not its referent | Staged blob matches target bytes; index mode is `120000` |
| Deleted path | Explicit deletion sentinel, such as `DELETED` | Path is absent using a non-dereferencing existence check, and there is no index entry |

Bind review to the full changed-path set: require equality between approved paths and staged changed paths, not merely that the staged paths are a subset of a larger approval. Reject unstaged source changes. Bind executable-bit and object-type changes as well as content; byte equality alone is insufficient.

Fixture-test the harness before relying on it: regular-file parity, tracked deletion, symlink-target parity, executable-bit changes, an unstaged byte edit, and replacement of a symlink with a regular file. Record fixture results separately from application gates.

For split independent reviews, partition the exact frozen file set, require concrete findings and recomputed identities from each reviewer, then verify the union covers the entire set without conflicting identities. Parent verification must still establish final gate success and current index/worktree parity before landing.

## Application release impact is not the dependency's major number

Inspect runtime and operating-system support floors, installer behavior and user-facing compatibility—not just source API compilation. Independently versioned desktop, CLI/source and bootstrap releases may need different bumps.

An upstream runtime that drops a previously supported OS is an application compatibility change. Verify the upstream release/breaking-change documentation, apply the repository's SemVer policy, expose the minimum in package/build metadata and download guidance, and add a focused regression. Do not use a routine patch bump solely because the work is called maintenance. Conversely, do not automatically major-bump an application for every dependency major.

Demonstrate RED against the missing compatibility declaration, then GREEN after the metadata/documentation repair. Rerun applicable gates on the final version/lock snapshot. Neither a source release bump nor a verification package authorizes production installation, publishing, or restart.

## Evidence hygiene and small compatibility repairs

- Give retries distinct log names or attempt identifiers. Never overwrite the original failing evidence with a passing retry.
- Record warning-bearing success separately from warning-free success; do not claim baseline parity without actually establishing it.
- Where filesystem tests require filename strings, explicitly request UTF-8 directory-entry encoding, for example `readdirSync(root, { recursive: true, encoding: 'utf8' })`. Preserve the assertions rather than suppressing type diagnostics.
- Schema-valid Dependabot YAML proves configuration shape, not remote enablement, permissions, alert health, or successful deployment. Keep those conclusions separate in the receipt.
