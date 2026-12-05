# Exact bot merge trees and runtime-aware maintenance closeout

Use with [fleet policy](workspace-dependency-maintenance.md) and [review/bot evidence](dependency-maintenance-review-and-bot-evidence.md). These are reusable verification techniques, not deployment authority or permanent dependency holds.

## Bot authority and version-policy precedence

John's explicit December 3, 2026 standing bot instruction permits tested patch/minor Dependabot PRs to be squash-merged and the applicable app PATCH bump to land immediately after the merged batch. For that specifically authorized workflow, do not manufacture a missing-same-PR-version blocker from older repository wording. Record the exception in reviewer prompts and complete the post-batch bump before closeout. Do not generalize this exception to other merge workflows.

- Verify author is the Dependabot app, the complete diff is dependency-only, and the highest update class is patch/minor. A patch primary dependency may contain ancillary minor changes.
- Never auto-merge a major, auto-approve, merge your own PR commits, bypass protection, or grant production activation.
- With application CI workflows, require their successful exact-head results. Empty checks/statuses/runs are not green. Without application CI, run actual isolated local gates when the user's policy permits that substitute.
- The generated `dynamic/dependabot/dependabot-updates` workflow is bot machinery, not application CI. Inspect tracked workflows and actual triggers; a nonempty workflows API response alone is insufficient.
- A plan-related protection API 403 is neither proof of an enforced review rule nor permission to bypass one. Correlate branch metadata and ordinary GitHub merge enforcement; do not buy a plan or change controls to manufacture access.

## Validate the actual current-base merge

GitHub's `refs/pull/N/merge` or API `merge_commit_sha` may describe an earlier base after another PR lands. Verify parents against freshly resolved authoritative main and bot head. Null `mergeable` means computation is pending, not a demonstrated conflict; local preparation may proceed, but publication must still satisfy current GitHub policy and fresh merge checks.

A multi-ref fetch produces multiple FETCH_HEAD records: `git rev-parse FETCH_HEAD` does not select the last requested ref. Fetch the desired ref alone or into a named local ref, then verify parents.

For an unchanged bot patch against newer main:

1. Fetch only authoritative main and bot head. Capture base/head SHAs, full changed-file set and complete patch hashes. Changed bot patch means refreshed static evaluation, not reused approval.
2. Compute `git merge-tree --write-tree "$BASE" "$BOT_HEAD"`. Require success and an unambiguous resulting tree. Conflict output may also contain an object hash; that is not success.
3. Create a fresh owned sibling worktree detached at BASE. Materialize the computed delta using `git diff --binary BASE TREE` and `git apply --index` in that candidate. No own commit or bot-branch rewrite is necessary.
4. Require the exact intended staged file set, no unstaged/new source changes, and `git write-tree` equal to the computed tree. Record SHA-256 for each changed file. Review `git diff HEAD`, not just the unstaged diff: these candidates intentionally have staged changes.
5. Run frozen strict-peer script-suppressed installation and canonical isolated gates. Give an independent reviewer the exact candidate, base/head/tree, small complete diff, changed-file hashes and immutable log/result paths. Request a bounded static verdict and evidence limits, not another fleet audit or raw API mirror.
6. Recheck base, bot head, policy and actual check/status state immediately before ordinary `gh pr merge --squash --delete-branch --match-head-commit "$BOT_HEAD"`. No admin/force option. Read the PR back after an ambiguous CLI/network result before retrying.
7. Verify the resulting squash commit's Git tree equals the tested tree. Revalidate each subsequent candidate against the new base; preliminary tests do not validate a later combined landing state.
8. Reconcile overlaps by content. A browserslist PR may already contain another PR's exact baseline-browser-mapping target. Close the duplicate only after reading equivalent landed lock content back, with an explanatory commit/PR link; do not add an ignore rule.
9. Land the authorized single post-batch app patch bump, synchronized lock changes and any independently verified ncu update. Verify remote version/SHA and primary reconciliation before marking version obligations fulfilled.

If tracked application workflows have no bot-head CI, inspect triggers, workflow state and permissions. When authorized, a verified `@dependabot rebase` comment can request a current-head retry without adding your own commits. Check for an existing same-day request to avoid spam, verify the remote comment, and reread actual checks/runs. An accepted request or changed head is not CI success. Exclude major PRs from automatic remediation/merge batches unless separately authorized.

## Keep pnpm gate configuration consistent

Use the same private store and effective security configuration for resolution, frozen installation, gates and Git-hook checks. On compatible pnpm versions, the exercised fail-closed form was:

```sh
pnpm --config.minimumReleaseAgeStrict=true --config.verifyDepsBeforeRun=error lint
```

Apply equivalent configuration to other canonical scripts where appropriate. `verifyDepsBeforeRun=error` prevents a run command from silently repairing/reinstalling dependencies; it does not skip dependency verification. Inspect the declared manager's supported options and effective configuration. If a gate attempts an automatic reinstall, diagnose store/config drift, restore consistency, rerun the gate, and retain the original failed attempt separately. Do not weaken release-age checks or reinterpret a harness failure as an upstream app defect.

## Distinguish continuous services from periodic oneshots

A no-activation audit must not assume every systemd start timestamp remains unchanged. A pre-existing periodic `Type=oneshot` service may execute normally during maintenance while PID is zero and state is inactive at both observations.

Capture unit type, PID, active state, start timestamp, result, TriggeredBy and relevant timer state/LastTriggerUSec before/after, alongside intended runtime file hashes/timestamps. Keep observed deltas visible.

Accept a timer-backed explanation only with narrow evidence: successful oneshot, unchanged inactive/PID-zero observations, the expected active timer pointing to that service, and LastTriggerUSec matching the observed new service start. Never waive a continuous-service PID/start change, failed service, unrelated trigger, changed artifact, or timestamp without matching timer proof. Report automatic timer activity separately from maintenance-issued activation; do not claim literal identity continuity for that unit.

Make the classification predicate independently testable. Counterexamples must reject a different unit, continuous service, failed result, nonzero/new PID, mismatched trigger time, inactive timer and wrong target. Preserve the initial diagnostic receipt before correcting an overbroad closeout assertion. Do not restart, disable or mutate a timer to force an unchanged-state result.

## Closeout preservation

Only retire owned successful candidates after archiving required artifacts/logs and proving intended content landed. A staged local merge-tree candidate whose index exactly matches the landed incoming tree can be reconciled with `git merge --ff-only LANDED_SHA`, then checked clean before removal. Preserve dirty/unique/failed or unmatched preliminary snapshots; their existence is not a blocker or another project.

Hold the nonblocking OS flock through latest-receipt writes. Verify release separately; after releasing ownership, do not rewrite the mutable latest receipt. Use a dated release-proof artifact or reacquire the same lock for another report transaction.
