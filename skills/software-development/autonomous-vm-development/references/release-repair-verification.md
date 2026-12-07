# Release repair verification

Use for source/runtime/receipt drift repairs, especially native services with staged artifact promotion. Keep implementation details in the repository-owned deployment documentation; this reference is a reusable review and verification checklist, not a replacement deployer.

## Completion-first communication

John's correction was: “Why are u bothering me without a fix”. Absorb subprocess completions and delayed reviews into the active task instead of forwarding each event. Deliver the verified requested outcome, or a genuine blocker requiring his action. Do not repeatedly announce already-known pending work. Reconcile callbacks with their exact candidate and run; a delayed failure does not invalidate a later independently recorded passing snapshot, and a delayed pass never overrides an unresolved reproduced defect.

Scope approval is not independent review. Missing CI is not green. Preserve existing guidance bytes and staging. Before an authorized restart, inspect whether startup triggers notifications, webhooks, writes or other externally visible actions; permission to restart one service does not authorize unrelated sends.

## Source and receipt contracts

1. Capture clean source before the build. Verify the complete Git tree against actual paths, blob bytes, filesystem types and executable modes; recheck source/HEAD before promotion. Freeze the checker so a build cannot replace its own verifier.
2. Distinguish tracked metadata from generated caches. A root directory may contain both. Preserve every tracked input, including tracked analysis metadata, while skipping untracked generated files before stat, read, symlink resolution or recursion. Do not drop tracked paths merely because their directory is normally a cache.
3. Preserve consumer schemas, including relative source-map keys and separate source/artifact/symlink roles. Test against the actual established fields, not guessed ones. A source receipt schema and an observer's receipt-summary schema can use different field names.
4. Exercise capture on the actual clean checkout, not just small temporary repositories. If dirty-source rejection is expected during development, commit only after gates/review and then exercise real capture without bypassing the guard. Repeat on the authorized canonical primary checkout before production activation.
5. Never repair provenance by labeling old output with current HEAD. Bind a new receipt to a genuine controlled build/activation, or retain and independently prove the historical recorded build. Source-only newer work remains pending, not implicitly deployed.

## Restart and signal regression recipe

A shell sequence `systemctl restart ...; restarted=true` is unsafe when INT/TERM traps immediately exit. A signal can arrive after restart completion but before the success assignment; EXIT cleanup may then restore old files beneath a new process.

Use a disposable fixture with fake build/systemctl commands and an inert local process, never production service actions. Have the fake restart signal its parent immediately before returning success. First assert RED: the old implementation restores old output. Fix the coordination, then require GREEN for:

- INT and TERM near successful restart completion.
- INT and TERM with uncertain/nonzero restart completion.
- A restart client killed by a signal even when the shell receives no signal.
- An ordinary unsignalled restart failure, preserving the established rollback behavior.

The handler must defer interruption exit until restart outcome is captured. During an interrupted/uncertain restart, do not restore old files beneath a potentially new invocation. Retain the old receipt when fresh emission did not complete, return failure without a success announcement, and do not perform a second restart as cleanup. Also test archive-copy and atomic-replacement failures, not just temporary-file creation failure.

## Evidence and reviews

- Give every run a distinct immutable directory. Store the exact candidate diff/hash, commands, exit codes and log hashes; assert that source stayed unchanged throughout verification. Shared overwritten temporary logs are not final evidence.
- A concrete reproduced failing review is not outvoted by approving reviewers. Fix it with a failing regression and obtain review tied to the new exact diff. Agent review is not a GitHub human approval.
- Inspect actual remote checks after publication: initially empty check lists can later populate. Do not infer success or permanent absence from the first query. Keep existing author/reviewer conventions and verify the actual PR and reviewer assignment.
- Compare published/merged source with the tested tree, verify clean canonical main equals remote main, and activate only through the authorized repository deployment command.

## Native and public release proof

Verify the complete declared source and emitted artifact inventories, not a convenient subset. Include symlink containment/targets and reject omissions, duplicates and role loss. Bind receipt evidence to the native executable/hash, canonical launcher, unit configuration/hash, PID, invocation and process start identity. Disk/PID/cwd alone do not prove which code a process loaded; use the controlled activation chain and state its limits.

Separately check direct service, local reverse proxy and public HTTP. Derive the entire JS/CSS asset set linked by the observed public document and compare served bytes with emitted artifact hashes. Use a fresh browser to verify hydration and an actual read-only database-backed path; record response status and reject missing-driver/module errors and unintended mock/service-worker interception. Do not store private data or response bodies when aggregate evidence suffices. Browser/VM vantage does not establish access from the user's own client network.

## Scoped incident closure

A healthy app is not permission to fabricate supported engine success. Preserve contradictory original incidents/material and archive them append-only when a verified replacement release legitimately supersedes them. Preserve unrelated/resolved records, unfinished work, newer source-only inventory and emission/delivery clocks. Do not turn a scoped verification into a newly dated fleet audit.

If instructed **DO NOT APPLY**, prepare only new scoped proposal files: no global edits or apply-path tests. Otherwise, when authorized to apply, require:

1. Complete real proof and a successful dry-run manifest for the exact current script/input hashes.
2. Independent code review plus parent review of the proposed state/latest/text outputs and preservation invariants.
3. Original-baseline compare-and-swap immediately before writes, fresh source/runtime revalidation and a non-overlapping monitor window.
4. Post-write hash/invariant checks. Three per-file atomic renames are not a cross-file transaction; preserve frozen originals and proposals for recovery.

A review blocked solely because it inspected an older manifest can be resolved with a new successful manifest bound to the reviewed script, exact hash checks and explicit resolution evidence. Do not rewrite the old review as a pass or ignore a real code concern.

Finally verify merged-source identity, live receipt/process binding, public proof, incident history and authorized retirement of the task-owned merged branch/worktree. Do not discard unrelated or unmerged work.
