# Workspace fleet reconciliation and safe retirement

Use for multi-project wrapper audits, stale operational evidence, and cleanup of merged sibling worktrees. This is a repair workflow, not permission for a scheduled read-only audit to mutate anything.

## 1. Inventory before interpreting the count

- Discover the live wrapper set; a report containing N projects does not establish N defects. Preserve intentional non-Git outer wrappers containing a canonical inner repository plus runtime, environment and backup directories.
- Classify each wrapper: versioned source, vendor/native operation, source-only/inactive, or retired runtime. Missing application Git history is not a defect in a native-service wrapper; missing deployment evidence is not automatically a defect in a source-only project.
- Record canonical checkout, authoritative repository/branch, HEAD, clean/dirty status, registered siblings, active runtime boundary and canonical receipts. Query live remote main without changing the source checkout. Preserve lookup failures as unknown until a bounded retry or another authoritative lookup succeeds.
- Keep unmerged work, missing-path registrations and pending release candidates separate from proven merged cleanup candidates. Do not interpret unavailable directories as clean worktrees.

## 2. Reconcile observations without inventing builds

- Freeze and archive original canonical receipts outside active runtime scope. Recheck the relevant source revision, all declared file hashes, unit identity, PID/start identity and authenticated read-only registration where applicable.
- Prefer a separately dated current observation or lifecycle section when old build evidence remains useful. If replacing current operational fields, preserve the original receipt and its build/test/version dates explicitly. An old test result must not inherit the new observation date.
- Update the canonical receipt the monitor consumes, not merely a detached proof file. Mark older deployment/activation receipts as historical when a retired lifecycle supersedes their PID/unit assertions.
- Retirement requires corroborated current-owner and consumer wiring, not simply a missing service. Never restart an obsolete daemon to make its historical receipt match.
- For an editable Python CLI, static provenance can be established without executing the client: inspect distribution metadata, console entrypoint, `direct_url.json`, and the top-level module spec; verify they resolve to the clean canonical checkout and record tracked-source/launcher/interpreter hashes. Keep this separate from dependencies, loaded modules, tokens, authentication and API success. Do not import the client merely to obtain its version.
- Unknown historical build provenance stays unknown unless trusted original evidence is recovered or a separately authorized traceable release is made. A current source match cannot reconstruct an old build date or commit.

## 3. Prove each worktree is actually incorporated

Immediately before cleanup, recheck the frozen worktree HEAD, branch, registration, empty tracked/untracked status, authoritative current main and exact merged PR evidence. A subagent audit is a dated preflight, not an authorization or a mutation-time lock.

- **Normal merge:** prove the frozen topic HEAD is an ancestor of authoritative main.
- **Squash merge:** ancestry of the original topic HEAD may legitimately fail. Require the exact PR head to match the frozen worktree, the PR to be merged into the correct repository/main, the squash merge commit to be an ancestor of current main, and an exact tree or complete delta correspondence. A similar title, closed PR or approximate diff is insufficient.
- Preserve original topic history before deleting a squash-only reference. One suitable archive is `git bundle create <archive.bundle> refs/heads/<topic> ^<verified-base>`; verify the bundle and its advertised head while prerequisites are available. Use a protected wrapper backup directory, not a production directory.
- Ordinary branch deletion should use Git's merged check. Non-ancestor/squash reference removal requires the explicit stronger proof, recoverable history and authorized retirement scope; never generalize it to arbitrary unmerged branches.

## 4. Check consumers and ignored/private files

- Inspect process cwd, executable/argv references and relevant unit/launcher definitions. Classify a reference instead of assuming every process using a worktree is production.
- Long-lived language-server helpers can retain a merged worktree as cwd. They are not proof the application is serving that tree. If cleanup includes their retirement, verify the exact helper role, ownership/cgroup, cwd and process start identity; stop only those helpers, never their gateway parent or an unrelated editor/service. Unknown consumers remain blockers. Recheck the gateway/service PID afterward.
- A clean `git status` does not account for ignored `.env`, caches or local generated outputs. Enumerate ignored entries with NUL-delimited Git output. Do not read or print secrets to decide their disposition.
- Preserve private or unassessed ignored entries by moving them, without dereferencing symlinks, to a protected inactive wrapper backup. Record original/destination paths and verify inode/device/mode preservation when the move stays on one filesystem. Preserve nested layout; do not move tracked parent directories. Recoverability matters more than freeing disk space.
- Remove one proven worktree at a time; recheck source main and local status. Do not use recursive wrapper deletion or broad pruning to clean a mixed set containing missing or unfinished worktrees.

## 5. Retire remote references without a race

Verify the exact merged PR and current remote topic SHA before deletion. If the remote head differs, preserve it. Use a deletion lease to avoid deleting concurrent new work:

```sh
git push --force-with-lease=refs/heads/<topic>:<verified-sha> origin :refs/heads/<topic>
```

This is a conditional deletion of a proven merged topic, not permission to rewrite main. Observe normal tool authorization; stop on a denial rather than disguising the operation. Read back remote absence. Report newly deleted branches separately from branches already absent.

## 6. Close out the fleet, not just a successful subset

- Re-enumerate all wrappers and source primaries. Verify source main equality, surviving registrations, retired-path absence, relevant active unit references and canonical receipt hashes after mutations.
- Preserve scope distinctions: declared hashes are not complete emitted inventories; package mapping is not process memory; check-only health is not a real boot/recovery; API registration is not physical voice playback or Telegram delivery.
- If a monitor carries obsolete handoff snapshots, replace only those factual instructions after verified reconciliation. Preserve its read-only contract, budgets, approval requirements and protection rules. Read back the updated configuration; do not claim a successful scheduled run without executing one.
- Report actual inventory/repair counts, private/history backups, verification evidence, and unresolved gates. A partial repair pass must not become a blanket all-production-certified claim.
- State a standing approval conflict once and keep authorized independent repairs moving. Generic confirmation does not silently waive a retained GitHub release rule, but do not create repeated approval-question loops or demand magic wording. Seek a clear policy exception only when needed for the blocked action.
