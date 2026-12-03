# Source reconciliation and review handoffs

Use when John challenges dirty primary repositories, feature branches left in canonical checkouts, missing PR notifications, or an audit that never became a repair.

## Separate the deliverables

An audit explains divergence. Reconciliation preserves and publishes the intended source and repairs checkout layout. A release activates approved main. Report each separately; a policy edit or report file does not repair a repository.

For an audit-only instruction, stay read-only. When John asks for reconciliation, complete the authorized publication and checkout work without repeatedly requesting permission for the obvious PR handoff. Keep merge, deployment and profile restart authorization separate. Unpublished work is not waiting for human approval.

## Keep primary main clean without losing pending work

1. Discover primary/sibling worktrees, remotes, live consumers, dirty/staged/untracked files and every commit ahead of release main. Include installed-only source; classify executable source separately from secrets, caches and mutable user data.
2. Put the complete candidate in a sibling worktree before asynchronous review. Run formatting/lint and make intended documentation edits BEFORE freezing the reviewer snapshot. Reviewers must inspect the candidate worktree, not a primary checkout that will change underneath them.
3. For clean committed feature work, use a sibling detached worktree pinned to the feature SHA, return the primary checkout to main, then attach the original feature branch in the sibling after it is no longer checked out elsewhere. Verify the preserved SHA and clean statuses. Do not delete the feature branch or rewrite commits to make primary main look clean.
4. For dirty work, preserve the explicit tracked patch and untracked allowlist in an isolated sibling candidate. Verify bytes and staged-vs-unstaged intent before removing the original changes from primary. Do not blindly stash/reset/clean or copy secrets and caches. If safe relocation requires more scope, name that exact blocker; do not leave primary dirty merely because deployment approval is pending.
5. Check live consumers before changing checkout paths. A built srv/ service may be independent, but a CLI, editable install or symlink can read primary source directly; a Git switch can change behavior without a restart.
6. Verify primary is on main, clean, and at directly verified release-main SHA. This completes checkout hygiene, not production convergence.

## Freeze first, review once

Dispatch independent review from the final candidate worktree with the exact base/head or staged+unstaged+untracked scope. Request hashes for code, tests, docs and configuration. Overlap necessary tests and PR-body preparation; do not keep editing files already under review or fill the wait with duplicate audits/probes.

On the review-result continuation:
- Compare returned hashes against the candidate, not a primary checkout already restored to main.
- Reproduce actionable findings on current bytes. Stale findings need confirmation, not speculative rewrites.
- Re-review only the changed scope if any reviewed file changed; an old approval cannot cover later test formatting or documentation edits.
- Continue the outstanding publication and cleanup work after a valid review. Do not turn every asynchronous checkpoint into a new optional follow-up task.

## Publish the complete candidate and notify John

Audit all commits included in the push. Verify account, repository identity and destination separately, preserve existing commit history, then publish the reviewed source under authorized scope.

Read the PR back from GitHub and check URL, base branch, head SHA, draft state and changed files. A draft created from an older remote branch does not contain a newer local commit. Push/verify the complete candidate and update the PR body before marking it ready or requesting approval. Do not create a partial draft merely to make the deliverable look further along.

Approval handoff must identify:
- Exact PR URL and what it contains.
- Ready-for-review versus draft/incomplete status.
- What approval gates: merge, then separately authorized production activation.
- Primary checkout branch, clean status and remote-main identity.
- Any remaining installed-only or artifact provenance gaps.

No PR means no human approval blocker. Independent review, failed verification, unpublished source and absent release authority are different blockers and must be named accurately.

### Verify review-request delivery separately

When John says “address the discrepancies and assign a review,” deliver both the complete scoped repair and the actual GitHub reviewer request. An independent technical subagent review is a separate quality gate, not a substitute for assigning the intended human reviewer. If the preceding finding is already resolved and “those discrepancies” would change the project scope, ask one bounded clarification rather than reviving arbitrary historical work. Keep review handoff separate from merge/deployment permission.

For a shared baseline repair affecting several open PRs, publish one focused baseline PR, verify its exact-head CI, and link the affected PRs to it. Request the intended reviewer on the baseline and affected PRs within scope and read back each assignment. A green baseline PR does not supersede red checks on unchanged dependent heads. Until the baseline is approved and released, report those dependent checks as still failing; only after authorized promotion refresh branches with expected-head guards and obtain their own fresh checks. Do not duplicate the common fix across unrelated dependency branches just to manufacture green status.

PR creation, reviewer assignment and user notification are separate effects. Read back the requested reviewers and reviews rather than interpreting a printed PR URL or CLI exit status as proof of assignment:

```bash
gh pr view "$pr" --repo "$owner_repo" \
  --json url,state,isDraft,headRefOid,reviewRequests,reviews
gh api "repos/$owner_repo/pulls/$number/requested_reviewers"
```

If the intended reviewer is absent and there is no review already satisfying the handoff, diagnose with the documented review-request endpoint. Do not retry a user-denied operation; this API diagnostic applies only to an authorized request whose outcome is ambiguous:

```bash
gh api --method POST "repos/$owner_repo/pulls/$number/requested_reviewers" \
  -f "reviewers[]=$reviewer"
```

An API response such as HTTP 422 with "Reviews may only be requested from collaborators" identifies an access prerequisite, not an unpublished PR or failing code. Check current repository access before proposing a scoped collaborator invitation; do not automatically add collaborators or expand permissions. Give John the verified PR URL directly and explain that formal reviewer assignment did not occur. Do not claim an approval was received, that a notification was delivered, or that deployment is authorized. A future repository may have different permissions: re-query rather than retaining a blanket restriction.

### Continue after reported approval without stale blockers

When John reports approvals, refresh the specific PRs rather than reciting the previous handoff. Read state, exact head, reviews and their commit IDs, merge commit, check runs and legacy statuses. Distinguish:
- Approved and already merged: synchronize the clean primary to directly verified release main; do not attempt another merge or approval request.
- Approved but still open with a failed preview: retain the actual failed gate. Approval does not turn local passing tests into provider deployment success.
- Dependent PRs with no recorded approval: the baseline review does not approve their changed heads. Keep their human review requests observable.

Resume steps already authorized by the existing reconciliation task. Approval notification is not blanket permission for unrelated releases, service restarts, retirement, or impersonated review.

After a shared baseline is released, use GitHub's guarded branch update rather than cherry-picking the repair separately into every dependency branch:

```bash
gh api --method PUT "repos/$owner_repo/pulls/$number/update-branch" \
  -f "expected_head_sha=$observed_head"
```

A successful response can mean the update was accepted asynchronously, not that CI finished. Re-read the new PR head and checks. Follow checks on each refreshed head, inspect nested subprocess return codes, and recheck current head/check rollup before saying green. A Python wrapper that prints a failed child's status can itself exit zero. Empty check sets, missing statuses, pending jobs, or source churn are not passing verification. Preserve the distinction between applicable successful checks and intentional changed-path skips.

Before fetching or synchronizing a sibling, query `headRefName` and head repository from GitHub. A local repair branch can track a differently named Dependabot branch. Never derive a remote ref from the local worktree label. Require a clean sibling and a fast-forward to the expected observed head; preserve unrelated work on disagreement. After real fresh success, update stale red-check comments/reports so the next session does not revive a cleared baseline failure. Record remaining review/preview/activation gates separately.

### Retire a squash-merged candidate by content proof

A squash merge can leave the reviewed head outside main's ancestry even when source trees are identical. Confirm the PR is merged, its frozen head and merge commit match the candidate/release, primary is clean on verified release main, and the candidate is clean with no unique untracked work. For exact tree equality, use:

```bash
git diff --exit-code "$release_sha" "$candidate_sha"
```

Only a zero exit establishes this complete-tree equivalence. If later main changes prevent equality, inspect the intended scope and preserve unique work rather than inferring redundancy. Remove only the proven-redundant worktree/ref under authorized cleanup scope, and guard a remote deletion with its currently observed SHA. Local branch deletion and remote deletion are separate side effects. Respect hooks on deletion pushes; correct the invocation's known tool environment instead of bypassing hooks or persisting a missing-tool restriction. Inspect which cleanup effects actually happened before retrying after partial failure.

### Make proof gates stop publication on failure

Before commit/push, compare the reviewed SHA256 manifest against BOTH current candidate files and staged index blobs (`git show :path`). Require the staged allowlist to match the intended reviewed files. For a focused freshness review, retain the matching hashes from the original review and replace only the changed-scope hashes from the fresh passing verdict; never substitute an unreviewed hash.

Use a fail-fast shell (`set -e`, with `pipefail` when pipelines are involved), checked subprocess return codes, or an explicit `&&` chain so a failed Python assertion/test cannot fall through into commit, push or PR creation. After publication, independently read the remote branch and PR head SHA; after relocation, verify the sibling candidate still matches the reviewed bytes and primary main is clean and matches the intended live remote main. Record candidate tests and restored-main tests separately because different revisions can legitimately have different test counts.

## Baseline-aware verification without disturbing source

For linting a changed file when baseline source is already stored in Git, feed the baseline blob to the same linter under the current project configuration rather than checking out/resetting files:

```python
baseline = subprocess.run(
    ['git', 'show', f'{base_sha}:{relative_path}'], cwd=repo,
    capture_output=True, text=True, check=True,
).stdout
result = subprocess.run(
    ['pnpm', 'exec', 'eslint', '--stdin', '--stdin-filename', relative_path,
     '--format', 'json'], cwd=repo, input=baseline,
    capture_output=True, text=True,
)
```

Compare rule IDs, locations and messages against the current-file run, not merely error totals. Identical existing style findings are not new regressions; report them without unrelated refactoring. Preserve import-for-registration side effects when applying lint fixes; use a narrowly justified annotation rather than deleting a required registration import.

Native-host integration tests may require the established host interpreter; determine the intended environment from project guidance and tests, not a permanent hardcoded assumption. Record interpreter, cwd, command, exit status, skips and reasons. A focused file pass does not replace a required final full-suite gate.

If a fresh verification rerun is explicitly requested, run the relevant direct command and report its result without changing already-passing code. Keep tests separate from publication and release completion. A duplicate evidence warning alone does not prove a code failure or authorize abandoning pending review/publication work.
