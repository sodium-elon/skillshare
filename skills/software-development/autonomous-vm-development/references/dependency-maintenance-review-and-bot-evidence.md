# Maintenance review, callback fixtures, and dependency-bot evidence

Use with [fleet policy](workspace-dependency-maintenance.md), [closeout contracts](dependency-maintenance-closeout-contracts.md), and [harness integrity](dependency-maintenance-harness-integrity.md). The latter covers symlink-aware instruction proof, baseline test-discovery contamination, explicit sandbox project identities, protection preflight and immutable reviewer output paths. These are reusable procedures, not permanent package exclusions or new landing authority.

## Authorization and transaction order

John's explicit dependency-maintenance exception covers matching release/lock changes, necessary narrow dependency API/config/test migrations, and legitimate instruction-ownership repairs. Do not retain an older rule that excludes every source migration. This exception does not authorize unrelated features, protection bypasses, publishing, runtime installation, deployment or restarts.

Finish one eligible project's review, commit, non-force push/read-back, primary reconciliation and receipt before expanding into another migration. Do not spend the closeout budget generating incidental probes while a required review remains outstanding. Preserve candidates blocked by real external boundaries; dirty Markdown alone is not one.

## Bounded independent review with explicit evidence limits

Freeze the complete changed/new-file set and SHA256 map before review. Include staged and unstaged diffs plus full contents of initially untracked files. Gate evidence must belong to that exact snapshot.

Use the available independent-review mechanism. For a required review that has not produced a usable verdict, avoid an indefinite stream of incidental tool calls or repeated duplicate reviewers. A bounded foreground independent context is an alternative when appropriate; verify the installed CLI flags first. One exercised pattern was a one-shot `hermes chat` with `--safe-mode`, explicit configured provider/model, `--source tool`, a small `--max-turns`, and a self-contained immutable diff/snapshot prompt. Request JSON only and prohibit writes, commits and pushes. Do not install a different agent merely to obtain a review. Do not turn a transient delivery/setup problem into a permanent claim that delegation or a CLI is broken.

Record the actual command, exit code, input digest and output-log digest. Quiet output can still contain a reasoning header or trailing session ID: extract the JSON object deliberately, then validate its schema and fail closed. Require `passed: true`, empty blocking/security/logic findings, an exact changed-file set and the expected snapshot hash map. Recompute file hashes immediately before landing.

A diff-only reviewer may copy supplied digests as snapshot bindings; it must not claim to have independently hashed files or rerun tests. Distinguish:

- independent static approval of supplied bytes/diff;
- controller-executed gates with real immutable logs;
- independent execution, only when actually performed;
- separate landing authorization and runtime activation.

Prior approval can be reused for byte-identical scope. Bind reuse to the full tracked-source map where available, including unchanged consumers/config, and obtain fresh delta review for every changed/new file. Never label an approved historical snapshot as approval of later repairs.

## Callback-start is not callback-completion

An event fired inside delivery can wake a test before a completion callback's `finally` block releases ownership. A subsequent request may correctly return busy. Do not change production concurrency behavior merely to satisfy this fixture race.

1. Run the exact failing test in a tight bounded loop and retain the failing assertion and exit status.
2. Compare relevant test and implementation bytes with authoritative base; unchanged bytes establish baseline provenance for those files, not proof the entire base suite passed.
3. Trace the event, delivery scheduling, callback return and lock release. Test each supported interpreter; scheduler differences can expose a race on only one.
4. Synchronize on the actual completion boundary. For a threading lock released by a worker callback, a bounded `lock.acquire(timeout=...)` followed by release can assert real ownership release before exercising a later request. Use only where the trace proves the callback can finish without event-loop progress; otherwise await a suitable completion signal asynchronously.
5. Keep original behavioral assertions. Do not add arbitrary sleeps, return fabricated success, skip the test or bypass the production lock.
6. Repeat the repaired narrow test, retry the exact failed full command, then run the full relevant interpreter/build/integrity gates. Freeze again and review the delta.

A demonstrated instance retained the exact farewell/end-signal and no-extra-agent-dispatch assertions; only the fixture's premature continuation was repaired.

## Diagnose bot failures from the exact landed SHA

Configuration presence and enabled security settings are not proof that the bot is healthy. Read back the remote default-branch config after changes; keep config proof, setting APIs, open alerts, open bot PRs and exact-head checks separate. An absent hosted application-CI run is not CI success, even when a dependency-graph job succeeds and equivalent local gates passed.

For a failed bot check:

1. Match the check/run to the landed SHA and fetch the actual failed job log, e.g. `gh run view <id> --repo <owner/repo> --log-failed`, using the authorized account.
2. Save full logs outside the conversation; return compact failure excerpts and hashes. Network traces can be enormous and must be credential-redacted.
3. Read the actionable error rather than assuming an earlier warning is causal. `security_update_not_possible`, latest resolvable version and earliest fixed version are different evidence from registry authentication or a lock-parser error.
4. Inspect the local resolved chain with the declared manager (`pnpm why <package>` where supported). Separately query current registry metadata for the owning direct package and intermediate parents.
5. If the newest stable parent still constrains the vulnerable child below the fixed release, record that precise upstream chain, tested current selection, impact boundary and revisit condition. Do not force an incompatible transitive override, remove a needed tool, suppress the alert, weaken release-age policy or describe the result as fully current.

For example, a December 2026 investigation found a latest-stable database-tooling dependency still requiring deprecated loader/core-utility packages, including `esbuild ~0.18.20`, while the bot required a fixed release at or above `0.28.1`. Treat these numbers as dated evidence, not a standing pin: query releases and dependency constraints again on each run.

Consult current official GitHub ecosystem docs. At that investigation, GitHub documented a security-graph blind spot for pnpm 12 two-document locks: routine version updates could work while alerts/security updates were incomplete. Existing alerts or a nonempty SBOM did not disprove the gap. Recheck the documentation and actual lock format; never downgrade the declared manager or weaken supply-chain policy just to manufacture apparent coverage.

## Evidence-complete closeout

- Use explicit per-manifest package-manager root and owning-lock mappings. Preserve independent nested roots and flag ambiguous dual locks rather than silently deleting one.
- Record versions by release surface. Do not report the first lexicographically discovered workspace package's version as the canonical application's release version.
- Keep registry, preparation, gates, review, landing, hosted checks, bot settings and activation as distinct states. Complete registry coverage does not mean every update landed or every vulnerability is fixed.
- Read back exact remote SHA/version/config and verify primary guidance bytes and unrelated staging/status preservation.
- Before removing a proven landed clean candidate, archive any artifact used as a deliverable and verify its digest/source parity. Preserve failed, dirty or unique worktrees. Historical gate `cwd` paths may disappear after cleanup; their logs and archived deliverables must remain available.
- Make receipt compaction idempotent: do not replace dependency counts with zero merely because a previous pass already removed raw dependency maps. Preserve immutable detailed evidence behind compact summaries.
- Hold the nonblocking OS flock through source work and receipt writes. Record holder termination/release honestly; do not overwrite another run's mutable latest receipt after releasing ownership. A final report-only transaction must acquire the same lock nonblockingly or leave a dated receipt instead.
- Summarize landed versions/commit links, real blockers or unknown coverage, and activation pending. Never imply merged source is the running service.
