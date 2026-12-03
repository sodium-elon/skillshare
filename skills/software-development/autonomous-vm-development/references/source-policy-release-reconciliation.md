# Source-policy ownership and release reconciliation

Use when dirty project guidance must become source-owned while release automation conflicts with a same-PR SemVer policy. Keep the requested repository allowlist explicit; adjacent projects discovered during inspection are not added to scope.

## Preserve before integrating

1. Inspect authoritative remotes, primary dirty files, staged changes and sibling worktrees. Never assume another worktree's staged tests belong to this repair.
2. Save byte-exact originals plus hashes in the project's own backup/evidence area before altering guidance. Include untracked AGENTS/CLAUDE files and dirty README text.
3. Implement in an isolated sibling worktree based on fresh remote main. Integrate unique guidance, changing only obsolete/conflicting instructions. Do not copy stale release claims verbatim merely to preserve bytes; preserve their original evidence and resolve the claims in the source-owned result.
4. Identify the applicable release manifest, not example manifests or deployed runtime copies. Bump once relative to current remote main; an existing candidate bump already satisfies this requirement. Update only lock metadata that actually records the root version. A lock with no root version need not change.
5. Reconcile primary main only after a normal merge, with concurrent-edit checks against preserved originals. Report unresolved primary dirt honestly. Do not reset or discard sibling worktrees to make status appear clean.

## Release identity is an end-to-end contract

Removing `npm version` or a version-writing script is necessary but insufficient. Trace:

`dispatch event -> release checkout -> version selection -> tag -> reusable test/build checkouts -> packed artifact -> publication`

All stages must use one immutable reviewed source identity. A release job checking out mutable `main` while a reusable publisher defaults to the dispatch event SHA can tag one version and publish another if main advances.

A suitable contract:

- Require release dispatch from `refs/heads/main`.
- Pin release checkout to the dispatch `github.sha`, rather than the mutable branch name.
- Pass that immutable SHA and expected package version as reusable workflow inputs.
- Pin every reusable test/build checkout to the supplied SHA, with an explicit event-SHA fallback for other supported entry points.
- Assert the inspected packed package version equals the expected release version before publication.
- Consume the already committed same-PR version. Do not create a post-main version commit, push main, or bump twice.
- Keep Python and npm release instructions separate when their version policies differ.

For retained/retired services, merging source repairs must not unexpectedly release or activate them. If reconciled with the user, change automatic post-main releases to explicit manual dispatch. Preserve existing test/security gates and source history. Do not dispatch, tag, publish, deploy, unmask or restart merely to validate source policy.

## Tests and independent review

Write a failing regression before each behavioral repair. Useful layers:

1. Workflow contract tests reject version-writing/main-pushing commands and obsolete bump inputs.
2. Execute the actual selector in a temporary directory with a known manifest; require unchanged bytes and exactly the committed version, not the next patch.
3. Verify main-only dispatch, immutable release checkout, and SHA/version handoff to every reusable checkout.
4. Execute the actual pack-inspector code against matching and mismatched artifact metadata; mismatch must fail with its intended diagnostic.
5. Preserve RED/GREEN logs and run full relevant suites, lint, formatting, types, build and package smoke checks. Keep established live-network exclusions explicit rather than manufacturing an entirely green claim.
6. Independent review must bind to final file hashes. If it finds a release-identity defect, retain the failed report, fix narrowly, refresh the snapshot and obtain a fresh verdict. A previously approved sibling repository remains independently actionable; a failed FLI-style pipeline must not be reported as approved because its selector tests pass.

If a delegated reviewer interface is not exposed, a separate native Hermes CLI process is a possible review route, using documented CLI options and explicit read-only source/no-Git-mutation scope. Authorize only project-local evidence outputs; independently verify its JSON verdict and hashes. Do not confuse local review with GitHub approval.

## Real GitHub gates, not generic reapproval

User approval of current repairs removes a generic ask-again blocker, not enforced GitHub protection. Inspect branch protection, applicable rules, required check identities and review decision. Required approving-review count plus `REVIEW_REQUIRED` with zero approvals is a real blocker; no protection bypass, admin merge or approving through another cached identity.

A protection endpoint error alone does not establish an enforced review requirement. Record its actual response and separately inspect PR state. Do not invent a human-review requirement on an unprotected repository.

Use explicit `-R owner/repo` for PR operations in fork checkouts: automatic gh repository inference may target upstream. Check CLI help/usage after unsupported flags instead of guessing variants.

## Hash-bound merge, primary reconciliation and candidate retirement

When resuming a delegated candidate, treat the summary as a locator, not evidence of live state:

1. Verify the review JSON verdict, its snapshot SHA-256, every reviewed committed blob, the covered changed-file set, and unchanged index/worktree. Match the full live PR head SHA to that candidate. Inspect hosted run `headSha`, event, jobs and steps, not only check names. Recheck current base and applicable version metadata.
2. If protection/rules APIs return a plan-level restriction, record the exact response and corroborate with branch `protected` / enforcement metadata and PR merge state. An API error alone proves neither protection nor its absence. Do not modify settings to enable merging.
3. Perform only the authorized normal merge, pinned to the reviewed SHA, for example `gh pr merge N -R OWNER/REPO --merge --match-head-commit SHA`; select a merge method actually allowed by the repo. Never add `--admin`. Read back `state`, `mergedAt`, and full `mergeCommit.oid`, then fetch main.
4. Verify the actual merged blobs against all reviewed hashes. If no unrelated base advancement occurred, compare entire candidate and merged Git tree IDs as a stronger invariant. With concurrent base changes, verify scoped inclusion and re-review interactions rather than assuming entire trees must match.
5. Before touching primary, compare live dirty guidance with byte-exact originals to detect concurrent edits. Once reviewed changes have landed, reconcile only owned overlapping files to identical incoming blobs, preserving originals in verified backups. Do not reset, stash or delete untracked guidance to get around a fast-forward collision. New/unrelated edits require a deliberate content merge and review.
6. Verify reconciled README/AGENTS/CLAUDE bytes equal `git show origin/main:PATH`, stage only these owned paths, and use `git merge --ff-only origin/main`. Verify final HEAD, tracked guidance, original backup hashes and remaining local changes. Do not create a duplicate integration commit. Clean status is expected only if no unrelated dirt existed.
7. Retire only the explicitly owned candidate after verifying exact head, clean status including untracked files, and merged ancestry. Use normal `git worktree remove` and `git branch -d`; no force, broad prune, or neighboring cleanup. Remote branch deletion is a separate scoped decision. For squash merges, ancestry may not prove inclusion; verify content and stop rather than forcing deletion merely because `branch -d` refuses.

## Exact authorized-reviewer handoff

A green required check does not satisfy a missing required approval. Discover a non-author authorized reviewer and query `repos/OWNER/REPO/collaborators/LOGIN/permission`; interpret eligibility in light of code-owner/other configured restrictions. Do not switch to a second cached account to manufacture independent approval.

Before requesting again, inspect `repos/OWNER/REPO/pulls/N/requested_reviewers` and PR GraphQL `reviewRequests`. Preserve an existing eligible request without duplicate notifications. Otherwise request via `gh pr edit N -R OWNER/REPO --add-reviewer LOGIN`, then read back both APIs. Paginated issue events can supply `review_requested` actor, timestamp and event ID, but historical events alone do not prove a request is still outstanding.

Return the exact current requested-reviewer object, reviewer permission and available event provenance. Distinguish "request verified" from "approval received". Leave the PR blocked while mandatory approval is missing; a later merge requires fresh head/base and gate verification.

## Durable closeout evidence

The requested JSON report should contain UTC observation time; PR/check URLs; full candidate/base/merge SHAs; applicable tree IDs; review, snapshot and source SHA-256 values; actual required gates; exact outstanding review request; byte-preservation and candidate-retirement outcomes; runtime observations; and unresolved blockers. Parse and validate the generated report, then compute its SHA-256 externally rather than creating a self-hash cycle.

For retired services, verify read-only unit and port state before and after source closeout. A masked/inactive unit and absent listener must remain so. Source merge, same-PR version bump and manual-only release workflow do not authorize a dispatch, tag/release, registry publication, deployment, restart or profile/global-state mutation.

Session example (2026-12-03, not current-state evidence): Garmin source-policy PR5 landed normally after Node 20/24 checks and committed-blob review-hash verification; primary was fast-forwarded only after guidance matched landed blobs, with original dirty bytes retained in backups. Only its owned clean merged candidate was retired. Boot-validator PR3 had successful strict `tests` but still required one approval; an existing `johnroma` request was verified through REST, GraphQL and timeline, with write access, instead of duplicating notifications or switching identities.

## Closeout under a bounded tool budget

Finish independently releasable repositories while another candidate is under review. Prioritize a verified commit/PR, hosted checks, merge and lossless primary reconciliation over repeated status reads. Keep enough budget for final verification and the durable closeout report.

If interrupted, report per project: candidate/head, committed versus staged versus unstaged work, exact failing tests, independent review status, hosted-check/merge status, preserved originals, and the next concrete missing repair. Never imply that a drafted input, passing local subset, open PR or approved sibling means the entire task landed.
