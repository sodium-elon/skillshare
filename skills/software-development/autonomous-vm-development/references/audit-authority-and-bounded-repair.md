# Audit authority and bounded repair

## Trigger and scope

Use for a quoted project/service drift report followed by a release-authority correction or authorization to repair multiple findings. Anchor the queue to that report and fresh live state, not stale troubleshooting history. Broader repair authorization does not make every historical feature desirable or waive repository protections. Stop or redirect when the user's latest task changes.

## Authority is a decision, not a remote name

1. Record the user's chosen owner/repository and release branch.
2. Query that exact remote's live main; inspect local tracking and all remotes. `origin` may legitimately name upstream while `fork/main` is production authority.
3. If current source and installs already match the selected authority, close the authority ambiguity using fresh evidence; do not manufacture a code change or gateway restart.
4. Update the existing audit's authority policy using its supported edit operation and read back the result. Preserve its read-only restrictions, delivery, scheduling and all unrelated policy. This is not permission for automatic repairs in future monitor runs.

## Separate inactive archives from executable ownership gaps

Backup-looking names alone are not enough: classify the files, inspect references when uncertain, and identify the actual loader/discovery boundary. Known inactive `.bak.*`, `*.bak.*`, `*.before-*` and old skill-entrypoint snapshots should not be conflated with active installed-only resolvers, scripts or vocabulary.

For authorized archival:
- Select exact inactive entries, not a recursive cleanup wildcard.
- Choose a new backup destination outside active plugin/skill roots; refuse overwrites.
- Compute a relative-path SHA256 manifest before moving; verify every archived file afterward.
- Compare active source-owned files against the authoritative release again.
- Preserve the archive and manifest. Archival is not deletion or proof of runtime behavior.

Apply the same classification in the monitor. A clean retained worktree whose head is included in release main, or whose PR is verified merged with equivalent content, is stale housekeeping—not a missing-approval candidate.

## Preserve dirty production source without changing the running artifact

When a service executes separate `srv/` artifacts, dirty primary source can be moved to a sibling candidate without replacing production:
1. Inspect staged, unstaged and untracked differences separately.
2. Create the candidate from the exact base; byte-copy only identified source/test files and verify source/candidate hashes.
3. Stage those files in the candidate. Restore only those exact primary paths after preservation is proven, then return primary to synchronized main. Do not reset unrelated changes.
4. Give reviewers the stable candidate path and immutable head/hash manifest. If a reviewer was assigned the old primary, refresh its target or treat the returned snapshot as stale; an inventory/advice task is not an independent security/logic approval.
5. Publish the complete PR, satisfy current checks and authorized approval, merge the verified head, synchronize main, then rebuild/install/restart from released main.

## Isolated dependency checks without purging shared modules

A sibling worktree may temporarily share existing `node_modules` for a bounded test. Some pnpm versions run an implicit install before scripts and reject a symlinked modules directory. Do not answer its purge prompt with `CI=true` or authorize deletion of the shared dependency target merely to run tests.

The verified per-command recipe is:

```bash
pnpm --config.verifyDepsBeforeRun=false run test:run
pnpm --config.verifyDepsBeforeRun=false run lint
pnpm --config.verifyDepsBeforeRun=false run typecheck
```

Use the project's actual script names. This disables only dependency reconciliation for that invocation—not tests, lint or typecheck—and assumes the existing dependencies are suitable. Confirm that the runner actually executed. Record that dependencies were shared; retain fresh locked-install hosted CI as the portable check. Do not assume an arbitrary environment-variable spelling reaches pnpm inside Git hooks. If hooks still warn, preserve their results and rerun explicit gates without the warning. No persistent policy or lockfile change is needed for this check.

## Artifact equivalence is narrower than release provenance

An isolated candidate build outside `srv/` can be compared file-by-file to the live built tree. Matching bytes prove equivalence for the enumerated files only. Check additions/removals as well as shared paths, and record the compiler/dependency/build settings when relevant.

This is useful evidence that already-deployed uncommitted code is the candidate being preserved. It does not mean the candidate was released, that dependencies or in-memory modules match, or that real provider behavior was exercised. After authorized promotion, build from verified release main, install with the established deployment command, restart only the intended consumer, and record declared artifact/dependency coverage honestly. Never stamp the current HEAD onto old artifacts as a synthetic deployment receipt.

## Recover conflicted and squash-merged housekeeping safely

A stalled rebase is not automatically unfinished functionality. Inspect the rebase original head, current step, index stages, worktree bytes, untracked files and closed/merged PR history. In an add/add conflict there may be stage 2 and 3 blobs but no base blob; preserve all available evidence instead of choosing one side blindly.

Before aborting or removing:
1. Archive the actual conflicted files plus the worktree's separate Git metadata directory (index, HEAD, ORIG_HEAD and rebase state). An archive of the working directory's `.git` pointer alone does not preserve that metadata.
2. Create a recoverable Git bundle for retained refs/history and verify it. A bundle alone does not contain uncommitted worktree or index state, so retain both forms of backup.
3. SHA256-verify archived contents against originals, then abort the rebase. Reinspect the resulting head/tree and dirty state.
4. Prove the original candidate is already represented by authoritative main. A squash merge can make ancestry fail while the complete tracked trees match; inspect exact tree equivalence and PR history. Do not replay already-released commits just to obtain shared ancestry.
5. Remove only the redundant clean worktree. For a missing-directory registration, preserve its index/metadata, inspect prune dry-run output, and retire only the verified stale registration. Do not prune an active worker.
6. Check each branch against the explicit release-main SHA before deletion. `git branch -d` can succeed because the branch is merged into its configured upstream, even when it is not merged into current main. Treat its success as a deletion result, not an ancestry assertion. Preserve unique work; do not force-delete based on a branch name or a closed PR alone.

An isolated `node_modules` symlink can appear as an untracked file even when ordinary dependency directories are ignored. Verify it points to the intended shared dependency tree, unlink only that link, then retry normal worktree removal. Do not use `--force` to bypass unexplained source changes or purge the target directory.

## Installed-only ownership and cross-turn policy repair

Use a role-based decision, not a blanket copy-or-delete rule:
- **Source adapter:** if active guidance references an installed resolver/helper, audit its imports and side effects, version the useful adapter in its owning repository, and add isolated tests. Do not invoke the real resolver merely to prove packaging if it can dispatch or mutate.
- **Profile-owned data:** mutable personal pronunciation/artist vocabulary may deliberately remain outside public source. Preserve its bytes and document ownership/consumer; absent repository content alone is not executable-source drift or permission to publish personal data.
- **Retired mutation helper:** a legacy JSON logger superseded by the current persistence path should not be canonized or executed to satisfy an inventory. Verify it is obsolete, quarantine it unchanged outside the active skill tree, and retain a hash/readback.
- **Historical snapshot:** archive outside discovery roots once classified; do not import obsolete guidance back into current source.

When preserving an installed session-readiness change, test its downstream effects, not only the pre-hook. Reproduce skill readiness established in one turn, an authorized dispatch in a later turn, and the matching post-hook receipt enabling only that turn/request's lifecycle event. Include failed dispatch, mismatched request, stale-turn receipt and inert editing-tool cases. Session-level readiness and turn-level authorization/receipts are different contracts. Mock actual transport boundaries; no physical playback is needed for policy regression evidence.

## Runtime classes and truthful provenance

Do not apply a compiled-web-app release recipe to every service:
- A direct-source Python service or editable Python installation has no separate application build; verify its selected source/install path and declare dependency/start-time evidence separately.
- An inactive oneshot unit may be healthy after exit zero. Inspect its latest execution and timer semantics rather than labelling `inactive/dead` an outage.
- A boot-only timer is not periodic. A later check-only success does not retroactively make its historical timer execution successful.
- Extracted vendor services and database/cache binaries need version, binary/package and operational-launcher identities; absence of an application Git remote is not proof of corrupt deployment. Do not rebuild or restart databases merely to eliminate an UNKNOWN label.
- Old failed PR checks remain current for that head until superseded. Expired logs limit diagnosis, not the reality of the failure; reproduce the canonical gate or obtain fresh checks before claiming resolution.

Keep declared artifact coverage and remaining dependency/process-memory uncertainty explicit. Avoid both fabricated universal provenance and unnecessary deployments driven only by overbroad audit labels.

## Review scheduling and completion

Dispatch the small prerequisite review separately from broad advisory inventory. Aggregating them behind one slow batch can hold a ready release hostage to unrelated research. Each task needs a bounded scope, stable source target and independently actionable result.

On a result: verify current bytes/head, resolve blockers, repeat changed-scope review, and resume the outstanding authorized release. Do not re-ask permission already granted or issue repeated generic progress summaries instead of advancing the gate. A checkpoint must name the exact blocker and remaining deliverables; the queue is complete only when required activation and cleanup are verified.
