# Read-only fleet dependency policy review

Use when a parent/controller requests local policy and compatibility analysis while retaining exclusive installation, registry and sequential-write ownership.

## Scope and deliverable

- Treat review-only as a hard execution boundary: no fetch/registry calls, installs, gates, checkout/staging/source edits, runtime activation or installed-Hermes/profile/skill changes. Write only explicitly authorized report artifacts. A report generator is an additional artifact: prefer the requested report alone unless reproducibility tooling is wanted.
- Read the supplied registry snapshot and instruction capture, then live workspace policy and referenced dependency-maintenance docs. Captured guidance may predate a newer explicit maintenance exception.
- Enumerate every requested repository, including non-JS and retired exclusions. Separate registry proposals from approved selections. Return concise actionable English plus a structured report containing evidence paths and SHA-256 hashes.

## Evidence collection

1. Parse large registry JSON structurally; extract project paths, authoritative remote, root manifests, manager, workspace patterns, own locks, proposed updates, excluded manifests and existing worktree list.
2. Read the actual project maintenance docs and applicable agent instructions. Capture meaningful compatibility pins, ncu rejects/targets, existing release-age exemptions and build permissions. Exact version syntax alone is not a deliberate hold.
3. Read current local worktree HEAD/status with optional Git locks disabled. Preserve staged versus unstaged distinctions. A maintenance branch whose HEAD equals main may still contain the entire uncommitted migration; branch equality is not evidence of landing.
4. Compute lock ownership from explicit workspace membership, not directory ancestry. Independent docs, bridges and sidecars need their own locks/gates. Coexisting npm/pnpm locks require an ownership finding, not an arbitrary choice or deletion.
5. Read latest execution receipts AND the failed command's log. Distinguish application regression, prerequisite failure, invalid wrapper command and unexecuted downstream steps.
6. Hash the exact files used as evidence, including current candidate changed/untracked sources relevant to findings. Verify JSON coverage and reread/hash evidence before reporting; flag concurrent changes rather than claiming a stable snapshot.

## Avoid false findings from primary/candidate confusion

Inspect **the candidate's own package.json** before asserting that a gate script exists or is missing. The primary manifest in a registry snapshot can differ from a modified candidate. A docs candidate may add a test script while a bridge legitimately has no script but does have Node test files.

A failed `npm run test` with `Missing script` does not prove tests failed. Identify the repository's real command (for example `node --test <bridge>/*.test.mjs`), quote historical results separately, and request a parent retry. If an execution recipe aborts on first failure, its later declared steps are pending—not passed simply because the recipe lists them.

## Historical evidence and current repair state

- Compare failed historical receipts with newer full-gate outcomes. Do not carry an earlier timeout/fixture/API failure forward as unresolved if a later full run supersedes it.
- Conversely, a source repair present now is not a tested repair merely because older gates passed. Report unstaged installer/config changes and untracked regression files as pending final verification/review.
- Tie each pass to its attempt and source snapshot. After subsequent dependency/source changes, rerun affected gates and full required verification; never copy green rows into a new candidate certification.
- Keep warnings distinct from exit codes: a successful build can still show malformed CSS, missing assets or deprecation/migration warnings worth review.

## Policy decisions to surface

- Document the upstream peer/engine range, selected compatible version and revisit condition; parent performs current registry revalidation. Time-based release-age holds must be revisited, not converted into permanent excludes or bypassed with new exemptions.
- Maintenance may permit narrow tested migrations and no-PR source landing without authorizing runtime deployments. Inspect push effects: a main push that triggers production hosting requires deployment authorization. Never disable automation to manufacture permission.
- Independent release roots and runtime Node-floor changes can change SemVer impact. Reconcile release-time auto-bumps/Changesets with same-change version requirements; do not double bump.
- Preserve legitimate modified/untracked guidance losslessly; it is not a blanket blocker. Actual overlapping ownership conflicts require deliberate resolution by the parent.

## Report checklist

All repositories accounted for; maintained roots and lock owners explicit; per-project gate commands labeled as required/not executed; selected holds distinguished from raw ncu output; candidate staged/unstaged status recorded; latest failures and remaining repairs actionable; retired/examples/non-JS exclusions explained; deployment/version automation restrictions prominent; evidence paths/hashes verified. State clearly that read-only review does not certify current gates or live runtime behavior.
