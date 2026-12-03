# Current-source review triage and narrowly scoped TDD

Use when an independent review reports several defects but repair and verification have different scopes, or an asynchronous report describes an older snapshot.

## Procedure

1. Read the original review, reproduction inputs and source hashes, then inspect current source and tests. A review is evidence about its snapshot, not proof of a current defect.
2. Separate **authorized repair** from **verification-only finding**. Record dirty state and the file/hunk allowlist; preserve unrelated changes. Approval does not authorize release operations.
3. Add a behavioral regression for a remaining authorized bug; confirm RED matches the reported symptom before production edits.
4. For an already-hardened finding, test the complete normalization-to-consumer path. An already-passing regression is coverage, not RED or a reason to rewrite production.
5. Force the downstream judgment that would exploit missing evidence while keeping unrelated fallbacks valid. Otherwise another data-validation branch can mask a broken evidence guard.
6. Make the minimal correction, rerun targeted regressions, then canonical full tests and typecheck in the same worktree after the last edit.
7. Report reproduced versus stale findings, exact execution results and edited scope separately. Preserve preexisting dirty/untracked work.
8. Obtain fresh independent review of the final snapshot and verify its reviewed-file hashes before claiming approval.

## Concrete evidence-guard pattern

The analysis-preflight integration exposed two useful classes of failure:

- **Cross-layer normalization mismatch:** SQL selected `lower(activity_type)` but the summarizer compared original strings case-sensitively. `Running` and `TREADMILL_RUNNING` disappeared from load and comparator candidates. Normalize only the comparison (`activityType.toLowerCase()`), preserving original candidate provenance. Assert 7/14/28-day totals and candidates plus non-running/date/finite/positive exclusions.
- **Metadata mistaken for observations:** a same-date wakeup header alone must not support recovery prioritization. Hardened normalization required a finite score in [0,100]; same-date sleep required positive finite duration or meaningful feedback. Test metadata-only readiness and absent/malformed sleep through parsing, forcing recovery Noul 0.95 and `recovery_context` while workout measurements/power remain valid. Expected: null normalized evidence, `reviewRecovery: false`, `review_focus`, and missing-readiness/missing-sleep/unsupported-priority gaps. Preserve the raw model hypothesis for audit.

The mixed-case regressions failed before correction while recovery-hardening tests already passed. That distinction justified one production normalization change, not a second unnecessary recovery rewrite. Test counts belong to their snapshot, not future suite expectations.

## Snapshot-bound approval and delayed handoffs

A delayed implementation report can truthfully describe an incomplete slice that the parent has since completed. A delayed reviewer can likewise report a genuine defect in superseded code. Neither report overwrites current source evidence.

- Require absolute/relative reviewed paths and SHA256 hashes, not merely `passed: true`.
- Read the complete saved JSON report when the notification is truncated. Parse it and fail closed on an invalid verdict or nonempty blocking lists.
- Hash every reviewed source/test/config/doc file against current bytes. A manifest mismatch means approval is stale; obtain review of the changed scope. Do not dismiss unchanged findings merely because another file changed.
- After a narrow fix, independently rerun canonical verification and the real read-only consumer probe where authorized. Re-review the final patch; do not reuse the failed verdict as approval.
- Freeze implementation during review. Continue genuine independent work, not duplicate review jobs or redundant tests solely to wait. A status checkpoint can say functionality is tested and review pending, but must not call the whole gate passed.
- Record tested, reviewed, installed, committed, pushed and deployed as separate states. In a dirty tree, never stage everything or reset/stash other work to satisfy a generic skill recipe.

## Separate code gates from external live evidence

Run the canonical test/typecheck gate and external-service probe as separate evidence-producing commands. If a later network call in one shell chain fails, retain the actual passing code results rather than relabeling them all failed; rerun the canonical command directly if the evidence tracker requires a fresh recorded pass.

A bounded live retry is appropriate for a transient service failure. Report the first failure and actual retry outcome without a speculative code repair or fabricated response. Keep inference-only and complete-CLI latency distinct; a successful retry may be slower than an earlier run and proves no latency guarantee. A read-only probe should pin the target identity, compare its canonical summary before/after, validate the returned brief, and keep prior comparator dates explicit.

## Minimal-delta proof for untracked production source

`git diff` does not expose a preexisting untracked file's baseline. Capture SHA256 before editing. For a single exact replacement, reverse only that replacement **in memory**, hash reconstructed bytes and compare with the baseline. Do not write the reconstruction back or claim this proves other files unchanged.

## Typed fixture pitfall

`Object.fromEntries` can produce runtime keys not exposed by the inferred TypeScript type. Assert candidate objects with `toMatchObject` and expected IDs/types instead of casting or changing production types merely for fixtures. Include an exact count where subset matching could overlook extra candidates.
