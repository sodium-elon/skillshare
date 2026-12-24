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

## Independent read-only dependency verdicts

### Authority and exact evidence binding

1. Treat the supplied base as the baseline. Already-landed bot/release work must not be replayed. Bind the review to the full staged changed-path set, index modes, worktree/staged blobs, saved diff, and an independently recomputed filename-to-SHA-256 map.
2. A read-only review does not inherit maintenance execution authority: no installs, asset regeneration, mutating gates, settings/auth changes, merging or runtime activation. Review existing command receipts and logs; state explicitly that they were not independently rerun. Read-only registry GETs can establish publication times, ranges and integrity without changing the candidate.
3. Discover matching receipts and count them programmatically. For every required gate, validate command, candidate path, exit code and independently recomputed referenced-log digest. Do not copy a manually counted total into assertions or conclusions. Evidence labels such as “isolated” are recorded claims unless the execution mechanism was independently inspected.
4. Check fresh-store claims against both the install log (store path, reused/downloaded/added counts) and installed virtual-store metadata. A frozen install and a strict-age resolution may be separate receipts: distinguish their actual flags rather than attributing all flags to both.
5. Create only the explicitly requested report. Use exclusive creation (`Path.open('x')`) so an earlier verdict cannot be overwritten. Validate JSON after writing and recheck candidate/prior-review hashes. Read-only mode `0444` is not filesystem-enforced immutability; describe the actual protection, and do not silently add stronger filesystem flags. If requested, return the path with a short verdict rather than an extended narrative.

### pnpm lock and native-bundler verification

- Parse YAML with `list(yaml.safe_load_all(...))`: pnpm can place the package-manager lock and application lock in separate documents. Check each separately. Flattening document dictionaries discards earlier importers/packages/snapshots and can hide package-manager changes.
- Validate snapshot-to-package metadata and dependency/optional-dependency targets across each complete document. Match root manifest/importer specifiers, package-manager version and integrity, and installed virtual-store lock metadata.
- Check new package registry integrities, incoming parent ranges and represented peer ranges using a real semver implementation. Report the checked scope precisely; graph closure is not proof that every historical registry parent declaration was revalidated.
- Validate bundler/native families together, including each retained esbuild branch, Rolldown, Rollup, Lightning CSS and Tailwind oxide when present. Match platform binding versions and lock records, then inspect applicable installed native manifests/artifacts without executing them if review scope is read-only.
- Merge registry dependency declarations with optional dependencies taking precedence. A package repeated in both groups is not missing merely because the lock stores it under `optionalDependencies`.
- Exclude registry-declared `bundledDependencies`/`bundleDependencies` from required independent snapshot edges. For example, a WASM native fallback may bundle its runtime helpers; inspect the declaration before flagging absent lock edges.
- Re-query release times and peers for compatibility holds. A newer RC being available does not prove the retained pin unsafe, nor that the newer RC is incompatible. State that the exact pin is retained pending its own compatibility/full-gate review; do not claim it is latest. A stable release with an incompatible bundler peer is a separate hold.

## Application release impact is not the dependency's major number

Inspect runtime and operating-system support floors, installer behavior and user-facing compatibility—not just source API compilation. Independently versioned desktop, CLI/source and bootstrap releases may need different bumps.

An upstream runtime that drops a previously supported OS is an application compatibility change. Verify the upstream release/breaking-change documentation, apply the repository's SemVer policy, expose the minimum in package/build metadata and download guidance, and add a focused regression. Do not use a routine patch bump solely because the work is called maintenance. Conversely, do not automatically major-bump an application for every dependency major.

Demonstrate RED against the missing compatibility declaration, then GREEN after the metadata/documentation repair. Rerun applicable gates on the final version/lock snapshot. Neither a source release bump nor a verification package authorizes production installation, publishing, or restart.

## Evidence hygiene and small compatibility repairs

- Give retries distinct log names or attempt identifiers. Never overwrite the original failing evidence with a passing retry.
- Record warning-bearing success separately from warning-free success; do not claim baseline parity without actually establishing it.
- Where filesystem tests require filename strings, explicitly request UTF-8 directory-entry encoding, for example `readdirSync(root, { recursive: true, encoding: 'utf8' })`. Preserve the assertions rather than suppressing type diagnostics.
- Schema-valid Dependabot YAML proves configuration shape, not remote enablement, permissions, alert health, or successful deployment. Keep those conclusions separate in the receipt.
