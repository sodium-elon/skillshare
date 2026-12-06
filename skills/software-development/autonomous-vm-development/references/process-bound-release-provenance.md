# Process-bound release provenance and lossless guidance publication

Use for stale runtime receipts, direct-source service activation, or publishing existing dirty operational guidance. Source ownership, runtime provenance, and independent approval are distinct claims.

## Preserve and authorize

Record the user's exact current scoped instruction in project-wrapper evidence, distinguishing merge permission from activation of a named unit. Record exclusions. Preserve original receipt and dirty file bytes, binary worktree/cached diffs, porcelain-v2 status, and index entries before changing anything. Hash originals and fail closed on concurrent changes.

Read project policy and the actual delta in context. Build a sibling worktree from current remote main and source-own only legitimate scoped guidance. Apply version-bump policy only to applicable manifests.

## Publish truthfully

Run real project tests and whitespace checks against the candidate. Local passes are not GitHub CI. Inspect exact head/base, draft/conflicts, reviews, checks and server gates. Merge normally with the reviewed head pinned; never bypass gates.

- Empty check runs/status contexts means no checks reported, not success. Combined status may say `pending` with zero statuses.
- A protection/rulesets API 403 is not proof of absent protections or passing checks. Record its limitation and consult available independent policy/GraphQL protection rules. Never change protections, visibility or plan to make merging work. If the task requires new enforced protections, an unprotected merge does not satisfy it.
- Policy-permitted documentation-only self-review remains self-review. Identify the executing agent; never invent independent approval, GitHub APPROVED reviews or delegation.

## Lossless reconciliation and retirement

Before normalizing the one owned dirty path, require current bytes = preserved bytes = reviewed incoming Git blob; confirm staging has not changed and no new unrelated dirt appeared. Only then restore that exact worktree path to old HEAD and fast-forward primary. Immediately verify preserved bytes, staging and main cleanliness. Preserve unrelated work instead of forcing a clean checkout.

Inspect all sibling tracked/untracked/ignored files before removal; preserve unique artifacts and confirm reviewed content is on main. A verified Git bundle can preserve squash-merged branch history. Remove without force, then retire only the task branches. Do not sweep other worktrees or stale branches into cleanup.

## Restart side-effect preflight

Startup can consume queues or retry notifications even without a test webhook. Read coordinator behavior and inspect retained queue/notification eligibility read-only before activation. Stop if startup can perform forbidden work; do not mutate unrelated queue state merely to permit restarting. Distinguish pending from eligible (for example `agent_completed=false` may prevent sending). Do not promise that a live listener cannot receive concurrent outside traffic.

## Controlled direct-source activation

1. Capture unit MainPID, invocation ID, start timestamp/monotonic identity, ExecStart, fragment/drop-ins, cwd and cgroup. Inspect `/proc/PID/exe`, executable hash and cmdline. A deleted running executable can differ from its current on-disk replacement.
2. Distinguish service interpreter from downstream launcher venv. `HERMES_BIN` pointing into a venv does not imply the notifier itself uses it. Inspect only safe allowlisted binding fields, never dump secret environment contents.
3. Declare scope before activation: all original receipt paths, application modules, consumed repo-owned guidance, applicable metadata, actual unit/config and native executable. Hash secret configuration without disclosing contents. Launcher/config hashes do not certify a whole venv.
4. Check declared tracked bytes against exact merged Git blobs and clean main. Test with the native interpreter binding when relevant; wrapper-local isolated test tooling need not alter service dependencies. Capture actual commands and outcomes.
5. Snapshot all declared hashes, then use the documented lifecycle exactly once for the authorized unit. Never rerun an activation script casually to refresh a report.
6. Require new invocation/process identity, expected native executable and launch path, startup journal, PID-owned socket and real read-only native health. Recheck declared hashes after activation and unit identity at closeout.
7. Together these establish a controlled activation chain; PID/cwd/disk alone do not prove a loaded revision. A separate import probe verifies import resolution, not the live process heap. Explicitly state that limitation.
8. Before atomically replacing the canonical receipt, require it still equals preserved original bytes. Record source/remote commit, process identity, activation method, full hash vector, exact health evidence and proof/original-receipt paths and hashes.

## Closeout

Keep project-local authorization, originals/diffs/index state, review and GitHub outcomes, tests, activation before/after, journal/listener/native-health, hash vector, closeout and evidence manifest. Do not update global monitoring latest or claim its consumer was fixed unless separately authorized and exercised.

Return PR URL/merge SHA, honest reviewer/CI outcomes, clean/staging/retirement result, unit before/after, exact health, receipt/proof paths and SHA-256, full declared vector when requested, and limits: no heap/code-object introspection, whole stdlib/venv guarantee, public-ingress proof, live webhook/notification or downstream agent execution unless actually tested. Unchanged source hashes can coexist with stale receipt commit/process identity; do not invent code drift.
