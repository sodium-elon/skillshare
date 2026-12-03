# Read-only project/service convergence monitoring

Use for scheduled audits and confirmation handoffs, not authorized repair/release work. Complement `canonical-service-git-convergence.md`; its promotion/runtime-exercise instructions require separate authorization.

## Collection and authority

1. Read declared workspace structure, deployment-boundary notes and prior notification state. Historical SHAs, PR states and receipts are leads, never today's proof.
2. Discover every wrapper's canonical primary and sibling `.git` directories/files; reconcile discovery with `git worktree list --porcelain`. Include nested sibling-worktree containers. Do not assume a source checkout exists for vendor/runtime wrappers.
3. Collect branch, HEAD, local main, porcelain status and relevant remotes without optional Git locks. Query `git ls-remote <declared-authority> refs/heads/main` using argument arrays, bounded timeouts and `ThreadPoolExecutor(max_workers=6)`. Never fetch/pull/checkout/reset/stash in a read-only task. Mask credential-bearing remote URLs and never emit environments or private message content.
4. Determine authority from release instructions and ownership. Origin may name a third-party upstream. With accepted WRITE access to John's canonical repository, prefer same-repository feature branches/PRs; collaboration alone is not a reason to create another fork. A stale fork main with zero commits ahead is not primary drift when canonical main agrees, and does not prove every fork branch is disposable. Enumerate all branch heads before proposing cleanup; compare ancestry and patch equivalence because squash merges/superseding changes can leave distinct commits without missing functionality. Preserve uncertain history and obtain explicit destructive-cleanup authorization. Never silently sync the fork, select upstream, change permissions or delete history to make an audit look clean.
- **Merged-branch worktrees are cleanup candidates, not drift to report.** For each sibling worktree, check whether its branch has been merged to the primary's main with `git branch --merged main`. A worktree on a merged branch with no open PR referencing it is a candidate for `git worktree remove` followed by `git branch -d`. Report these as actionable cleanup items, not as unresolved checkout drift. John explicitly expects these to be cleaned automatically — don't ask, just remove them. The alpharunner workspace is the canonical example: `sportscoach-current-voice-scope` was merged to main with zero ahead commits and no open PR, so the worktree and branch were removed.
5. For current remote-main byte comparisons, use local Git objects only at the exact freshly queried SHA. If absent, use immutable read-only GitHub tree/blob APIs. Failed `git show` does not prove a blob is absent.

## Batch systemd and runtime ownership

- List loaded/all services, installed unit files and timers in both user and system scopes. Batch `systemctl show` for Id, ActiveState, SubState, MainPID, FragmentPath, DropInPaths, WorkingDirectory and ExecStart.
- **Exclude uninstantiated templates such as `name@.service` and `name@.timer` from show batches.** Retain actual instances (`name@instance.service`). A template can make a whole batch fail without returning its other units. Capture return code/stderr; an empty failed batch is UNKNOWN, not an empty healthy scope. Retry valid-name batches and confirm coverage.
- Map PID cwd/exe/cgroup and listeners to production units and preview slots. Classify VSCode, language servers and editor helper processes separately; cwd in a dirty repo is not a production deployment.
- Refresh service/PID mapping after any observed concurrent deployment. An inactive timer-driven oneshot is not inherently failed; inspect Result/exit status and timer waiting/elapsed/next-trigger state.
- Preview slots are shared. No listener means no hosted preview; an HTTP 200 without candidate process/worktree ownership proves nothing about a specific PR.

## Artifact and installed-byte scope

- Generic hidden-directory exclusion must not skip framework **`srv/.output`**. Keep caches and dependency directories explicitly excluded and state hash scope honestly. A manifest that accidentally hashes only `run.mjs` must not be called a complete runtime tree inventory.
- Inspect bounded receipt locations and validate their recorded hashes against current artifacts. Framework manifests/timestamps, a receipt containing only a source SHA, and entrypoint continuity do not prove full bundle/dependency origin. Never manufacture provenance by stamping today's HEAD onto old output.
- Preserve installed-only helpers/references and inert backup files. Classify backup suffixes such as `.before-*` as inert, not active release code.
- Enumerate source-owned skills/plugins across current profile roots plus configured external skill directories. Compare actual installed bytes against remote main AND primary/pending worktrees. Include relevant wheel/package code; do not describe an entire native installation as drift when only the copied skill/plugin differs.
- Installed disk equality is not proof of exact memory-loaded module bytes. Direct interpreted-source services and built services need different boundary descriptions; neither a clean checkout nor active PID certifies dependency/runtime provenance.

### Palladium boundary leads discovered in this audit

Recheck these paths rather than assuming they stay current:

- music_preferences package: shared Hermes venv site-packages.
- music_playback and music-domain: music profile plugin/skill roots.
- voice_stack and home_assistant: default Hermes plugins root; compare against both declared upstream and deployment fork until authority is settled.
- Sportscoach: AlphaRunner source-owned skill trees versus Sportscoach installed skills and installation manifest.
- Coder approval/deploy skills: github-pr-notifier canonical `skills/` directory, configured as external skills; read-only monitoring does not modify/restart Coder.

## PR handoff and snapshot invalidation

Query open PR metadata, actual requested reviewers, reviews and checks. Verify the full candidate SHA is published. For retained feature worktrees with no open PR, check bounded closed/merged PR history for that branch/head before reporting pending work. A squash-merged branch may not be an ancestor of current main; negative ancestry alone does not prove it is unmerged. Closed unmerged candidates are not awaiting approval either. No PR means no GitHub approval handoff.

A scan can overlap a real approved deployment. In the observed case, the initial AlphaRunner PR was open; final HEAD verification detected new main, and a live PR query proved John had approved and merged it. Runtime hashes/PID then changed during verification. The correct response was to refresh only affected evidence, stop asking for the completed approval, and retain remaining installed drift/provenance gaps—not repair or duplicate the deploy.

Refresh together: authoritative main, primary branch/HEAD/status, candidate PR/reviews, installed comparisons, artifact hashes/receipts, and unit/PID ownership. Recheck final bytes. Use bounded refresh attempts; persistent churn becomes an explicit concurrent-release limitation, not an endless wait or fabricated stable snapshot.

Jev can classify compact semantic ambiguity in a single batched Choice request. Code owns SHA/hash/port violations. Keep raw probabilities/confidence and evidence scope; revised evidence invalidates old judgments even if the winning label is unchanged. Low confidence never creates unique work absent deterministic evidence or suppresses a verified violation.

## Baseline versus bounded daily delta

Do the expensive boundary investigation once, then reuse its data as leads for fresh bounded checks—not as permanent truth. Daily collection should refresh canonical/remote refs, relevant installed/artifact inventories and hashes, PR/check state, service ownership and preview listeners. Parse prior large JSON programmatically; emit compact facts instead of dumping whole manifests, code or historic reports into model context. Batch independent remote queries and narrow Jev judgments. A fast Jev call does not make a many-turn reasoning loop a fast audit.

Use a collector wall-clock deadline, per-process/network timeouts and bounded workers where real execution limits matter. A stated prompt budget or maximum tool count is not an executable timer. At budget, stop deeper investigation, retain unresolved findings and explicitly identify unchecked scope. Do not transform missing coverage into healthy status. A scheduled monitor is not the place to investigate CI logs or repair failing checks; report their current status for confirmation.

If an approved release overlaps collection, refresh that project once, then label continuing changes as release-in-progress/unknown. Do not repeatedly re-scan the machine or duplicate the deploying worker's actions. Keep observation, inference and authorization separate.

Inline collection code and temporary helpers are scratch, not a new maintained deployment. Remove only known completed helpers after verifying no scheduled job/process depends on them. Keep factual reports/state. A reusable maintained scanner belongs in an authorized versioned repository with tests and release provenance—not as loose Python files in a reports directory.

## Verify the real scheduler and notification behavior

1. List existing jobs first; create/update one dedicated convergence job without changing the email cleaner.
2. Discover the actual Telegram destination from authorized configuration/existing delivery metadata. An origin tied to a CLI is not Telegram delivery. Set an explicit destination and state the schedule's timezone.
3. Run the real job once. Read back report/state, saved response, execution status and scheduler delivery result. Report creation or `last_status=ok` alone does not establish messaging success.
4. Run again with unchanged evidence to exercise deduplication. Verify exactly `[SILENT]` and the scheduler's suppressed-delivery record; a quiet terminal is not proof of intentional silence.
5. Re-read final persisted schedule/target/tool scope after changes. Match claims to the tested configuration. Restrict capabilities to necessary monitoring tools and explicitly forbid post-task skill/profile writes. These restrictions are not an OS security sandbox.

Use stable fingerprints and due checks against pre-run delivered state; do not advance notification timestamps repeatedly within one scan. Keep acknowledgments linked to John's real decision and expiry. Snapshot-specific raw Jev answers cannot bless later, changed evidence.

## Notification transaction and final report

Keep previous delivered state immutable while collecting provisional snapshots. Compute stable finding fingerprints excluding timestamps, retain actual bounded acknowledgments, and calculate NEW/MATERIAL/weekly-due notifications against that original state. Finalize current audit and notification state once after the final evidence pass. Saving a provisional snapshot as already notified can suppress findings during an in-run refresh even though no message has been delivered.

Resolve findings independently: live merge evidence resolves pending approval, not an incomplete install or build-provenance gap. Preserve unresolved records when coverage is unknown. Keep scheduler delivery separate from report writing; no manual messaging and no recursive cron creation.

User-facing closeout: actionable confirmed drift, primary/remote mismatch, provenance unknown, missing approval environments, exact PR links and narrow proposed decisions. Name concurrent release work without implying this monitor performed it. Provide the local detailed-report path when the concise message omits evidence. Never declare everything synced while runtime provenance is missing.
