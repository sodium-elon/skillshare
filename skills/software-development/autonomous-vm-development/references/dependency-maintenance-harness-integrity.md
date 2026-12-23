# Dependency-maintenance harness and closeout integrity

Use with [fleet policy](workspace-dependency-maintenance.md), [isolated trials](isolated-dependency-maintenance.md), and [review/bot evidence](dependency-maintenance-review-and-bot-evidence.md). These are general verification techniques, not permanent dependency pins or environment limitations.

## Check landing policy before expensive preparation

For each authoritative repository, inspect fresh default-branch protection, required reviews/checks, rules, workflows, hooks and deployment evidence before substantial installation/review work. A bot-config-only change is still subject to the same landing policy. Owner/admin membership and `enforce_admins: false` do **not** authorize bypassing required PR reviews. Under John's no-manual-PR exception, preserve a useful candidate and report the exact required approval/check context when it cannot land normally; do not change protections or create a manual PR.

Do not equate every HTTP 403 with a permission failure or every HTTP 404 with no protection. A private free-plan repository may explicitly report that a protection/rules feature requires GitHub Pro. Keep that feature-unavailable response separate from arbitrary authorization failures. Recheck branch `protected`, repository push permission and exact API messages. Only an ordinary non-force, server-enforced push may be considered where otherwise authorized; unknown policy or rejection is not permission to bypass it. Do not buy a plan, make a private repository public, or weaken controls to finish maintenance.

## Git representation versus dereferenced instruction bytes

A tracked `CLAUDE.md` may be a symlink to `AGENTS.md`. `Path.read_bytes()` follows the symlink, while a Git blob for mode `120000` contains the **link target**, not the referenced Markdown. Comparing those directly can falsely fail after a completely successful push and primary fast-forward.

1. Capture the initial index/staged state, file types, symlink targets and dereferenced guidance content separately. Use `lstat`/`is_symlink`; a dangling link needs explicit handling rather than an `exists()`-only check.
2. Inspect the authoritative entry with `git ls-tree <sha> -- <path>`.
3. For regular files, compare working-file bytes with `git show <sha>:<path>`.
4. For mode `120000`, require the working entry to remain a symlink and compare `os.fsencode(os.readlink(path))` with the Git blob. Separately verify that the resolved guidance file's content and ownership remain preserved. A regular file containing the target name is not an equivalent symlink.
5. Regression-test regular files, symlinks, target changes, missing entries and changed referents. Do not dereference a link while copying it into a candidate and silently convert its tracked type.

A verification failure **after** push does not mean the push failed. Read back remote SHA/version, candidate commit, primary HEAD/index/status and guidance representations. Resume only the unfinished verification/receipt phase. Do not replay a commit/push, rewrite main, add an empty patch bump, or repair correct application source to satisfy a broken receipt assertion.

## Baseline fixtures must stay outside test discovery

Ignored directories are not necessarily excluded by test runners. A complete unchanged-source baseline placed under an ignored candidate `.output/` directory can be rediscovered by Vitest during a pre-push hook, doubling the apparent suite count even though no extra application tests exist.

- Prefer a separate sibling baseline worktree or an external disposable scratch directory, with its own sandbox and controlled writable outputs.
- If a source baseline is temporarily nested under the candidate, inspect the runner's actual discovery rules; never assume Git ignore rules control discovery.
- Archive baseline logs and digests, then remove only that owned generated baseline **before** final canonical gates and commit/push hooks.
- If discovery contamination already happened, record the real breakdown honestly, remove the owned fixture, and rerun the exact canonical command against the frozen candidate. Do not count baseline copies as distinct application coverage or weaken test exclusions to hide the harness mistake.
- Compare diagnostic identities/source positions and relevant unchanged bytes when classifying baseline warnings. Preserve existing diagnostics and real exit codes; a baseline warning is not permission to suppress it.

## Sandbox writable paths follow project identity, not log labels

Use an explicit canonical project identifier to derive disposable HOME, cache/store paths, temporary environments and writable mounts. Do not infer identity with `label.split('-')[0]`: legitimate project names contain hyphens.

If a label-derived fallback is necessary, select the longest exact known project prefix (`label == project` or `label.startswith(project + '-')`) from the inventory. Test colliding/hyphenated names and require every intended write path to be under a writable mount. Keep production paths read-only and credentials hidden.

For a harness-only mount/path failure, preserve the failed attempt log, fix and regression-test the path mapping, then rerun the **same install argv** with a new immutable attempt label. Continue through frozen installation, strict peers and the full project gates. Do not alter source, package-manager policy or release-age exemptions to compensate for a sandbox error.

## Keep pnpm store and execution policy consistent across subprocesses

A private-store install is not enough: subsequent `pnpm exec`, package scripts, nested `pnpm` calls and Git hooks must resolve the **same store and policy**. Verify the declared manager's actual configuration inside the sandbox rather than assuming environment-variable compatibility between pnpm implementations.

For pnpm 11's JavaScript implementation, the verified configuration prefix is `pnpm_config_`; `npm_config_store_dir` alone did not set its store. Use an allowlisted environment such as:

```sh
pnpm_config_store_dir="$PRIVATE_STORE"
pnpm_config_minimum_release_age_strict=true
pnpm_config_verify_deps_before_run=error
pnpm_config_ignore_scripts=true
```

Apply strict-age settings only where they preserve the project's existing security policy. Explicit install flags remain authoritative; propagate the corresponding environment to nested commands as well. If a mixed-version harness retains `npm_config_store_dir` for another consumer, also supply `pnpm_config_store_dir` and verify the resolved value.

Before executing tools:

1. Run `pnpm --version` and `pnpm config get store-dir` inside the exact sandbox. Assert the latter equals the intended private store; inspect `node_modules/.modules.yaml` to confirm the installed tree points there.
2. Keep `minimumReleaseAgeStrict` consistent with the resolution/install. A different effective config can make pnpm's dependency preflight request an automatic install even when the lockfile itself is current.
3. Set `verifyDepsBeforeRun=error` for execution so a verification command cannot silently become an install. Keep lifecycle scripts suppressed during dependency verification; explicitly run only inspected required tooling.
4. If `pnpm exec` fails before the requested binary starts, compare a direct `node_modules/.bin/<tool> --version` probe with pnpm's effective config. Preserve the failed log and retry the **same requested tool argv** after correcting the harness environment, under a new immutable attempt label.
5. Leave common Git metadata/hooks and production paths read-only during gates. An automatic install must not be allowed to run root `prepare` and reinstall shared hooks. A blocked hook-write attempt is a harness finding, not evidence that the dependency or application is incompatible.
6. After repairing the harness, complete the clean frozen private-store install and full project gates. Record initial failures separately from final passing results; never weaken source policy to accommodate a harness mismatch.

This is a reusable configuration/verification recipe, not a permanent claim that pnpm or the host filesystem is broken. Recheck effective settings when the declared manager changes.

## Reject resolver-created policy exemptions before accepting gate results

Treat resolution as a transaction over manifests, the owning lockfile **and** install policy. Capture their exact baseline before an owned candidate changes, and inspect policy diffs immediately after every install/resolution, before launching gates. A successful install may have auto-added release-age exclusions; subsequent green tests do not validate that policy relaxation.

1. Remove only unintended newly added exemptions, preserve existing approvals/exclusions, and retry the unchanged strict frozen install. Retain the failed attempt and its publication-time/cutoff diagnostics.
2. If a proposed release is genuinely too young, retain the previous supported direct spec rather than adding an exemption. An already-mutated lock can keep the rejected resolution despite that manifest repair. Archive the rejected lock outside source, restore **only the owned candidate's** known-good baseline lock when no unrelated lock edits would be lost, and resolve again with the original strict-age policy. Do not reset the primary checkout, weaken peers, or overwrite concurrent work.
3. Reinspect the complete manifest/lock/policy delta. Reproduce in empty node_modules with another empty private store, propagate the same effective store/security configuration through gates and Git hooks, rerun full gates, and obtain review bound to the final hashes.
4. Use new immutable attempt labels and log paths. Mark earlier passing runs under relaxed policy as historical, not final proof. Correct applied-proposal and before/after receipt fields when a proposed dependency was held back; the ncu proposal is not the final installed version.

This records a policy-preserving retry technique, not a permanent package exclusion or a claim that a particular release is still too young. Recheck publication times and compatibility on the next run.

## Respect ncu configuration precedence

A blanket `--target latest` CLI argument can override a repository's custom `.ncurc` `target` function. Preserve raw latest-release discovery as separate evidence, but run a policy-aware ncu pass without the overriding target flag for actual proposals. Record intentional rejects/targets and independently query their current registry releases and peer constraints; hiding a package from ncu is not proof that its hold remains valid. Never use the raw discovery output as permission to replace local links or bypass documented compiler compatibility.

## Targeted transitive security refreshes need whole-delta review

Direct-dependency upgrades can leave advisory-fixing transitive patches unresolved in an existing lockfile. Inspect actual parent paths with `pnpm why <package> --json`, compare parent ranges with current registry/advisory metadata, and check the declared manager's `update --help`. One verified pnpm invocation is:

```sh
pnpm update "$PACKAGE" --depth 100 --lockfile-only --ignore-scripts \
  --strict-peer-dependencies --config.minimumReleaseAgeStrict=true
```

Run inside the isolated candidate with its consistent private-store environment. Preserve the project's existing age policy rather than copying flags blindly. Omit `--latest`: this is a parent-range-respecting transitive refresh, not permission to override incompatible majors or add direct dependencies.

- Inspect **every** resulting version transition. A targeted update can patch several simultaneously installed major lines. The verified minimatch refresh advanced both 11.0.9 → 11.0.10 and 10.2.5 → 10.2.6. Recording only the initially targeted advisory branch understates the actual diff.
- Verify every changed line's parent ranges, registry integrity, publication age, package/snapshot keys and graph references. Report constrained older parent branches separately; never infer that the entire tree is repaired.
- If a change occurs after review starts or completes, retain the original snapshot, diff, logs and verdict unchanged. Freeze a uniquely named next snapshot, repeat clean frozen installation into empty `node_modules` with another empty private store, rerun applicable full gates, and obtain new hash-bound review. Never land using approval of the previous lockfile.
- To review the exact delta without creating baseline fixtures, reconstruct earlier files **in memory** from base Git blobs plus the saved unified diff, verify their original hashes, then compare with the current candidate.
- Record all final before/after transitive versions and refresh remote alert observations after landing. Alert disappearance alone is not proof of complete dependency-graph coverage.

## Service continuity checks must distinguish daemons from timed jobs

Do not require every discovered service's execution timestamp to remain identical throughout source maintenance. A timer-triggered oneshot can legitimately execute during the job without any service command from the agent.

When a read-only before/after probe changes, inspect `systemctl --user show <unit> -p Type -p TriggeredBy -p ActiveState -p SubState -p Restart -p NRestarts`, then query the identified timer's `LastTriggerUSec`. Distinguish normal scheduled execution, unexplained daemon replacement and authorized activation. Do not restart anything to make the comparison pass. Require stable identities for the actual updated long-running app services, preserve sampled runtime hashes/mtimes where captured, and explicitly record independent timed-job activity. Timestamp/disk continuity still does not establish loaded-release provenance.

## Keep independent review outputs immutable

Give each asynchronous or foreground reviewer a unique output path. Never write a controller-generated wrapper or fallback verdict over another reviewer's artifact, even if its completion notification has not arrived. Read and preserve existing content first; keep raw verdicts, input/log digests and the controller's selected-review pointer separate.

Pass the current authorization exceptions explicitly to reviewers. For John's authorized Dependabot patch/minor batches, the applicable app patch bump may follow the merged batch; absence of an in-PR app bump is not itself a blocker. If a reviewer applies an older rule, preserve the raw verdict and record the corrected authority interpretation separately. Real blockers such as missing exact-head application CI, major-version migrations or enforced reviews still stand. Never rewrite a review artifact to manufacture approval.

A bounded foreground independent static review is appropriate when required review delivery has not produced a usable verdict; it is not an excuse for indefinite incidental probing or repeated duplicate reviewers. Verify CLI flags, submit the complete frozen diff and file-hash map, prohibit writes, and parse JSON deliberately around possible headers/session metadata. Require empty blocking/security/logic findings and exact hash-map coverage. A reviewer that copies supplied digests provides snapshot binding, not independent filesystem hashing or execution. The controller must recompute current hashes, retain real gate evidence and resolve any material later finding against the actual source snapshot.

## Postlanding checks: identify the workflow before interpreting the result

A commit can have both successful application CI and a failed Dependabot security-update job. Do not select the first Actions run returned by an API call and treat its outcome as the application's quality result. Pin the landed SHA, enumerate **all** its check runs/workflow runs, and record workflow name, event, run ID, head SHA and conclusion separately.

1. Verify authoritative remote SHA/version and primary reconciliation before interpreting postlanding failures. A failed auxiliary job does not mean the source push failed; never replay the push, add an empty bump, or change correct application source merely to make a receipt green.
2. Watch the identified application-quality run with a bounded timeout. Independently inspect every failed check. Retain the full failed log outside source and print only targeted diagnostic excerpts rather than flooding the conversation with registry-request logs.
3. For Dependabot `security_update_not_possible`, extract the dependency, latest resolvable version and earliest fixed version. Trace the installed lockfile's parent edges, then query current published parent ranges and releases. Distinguish an upstream range constraint from bot parser/lockfile recognition errors, registry/auth failures and application regressions; incidental log messages are not proof of root cause.
4. Check whether a supported parent update removes the vulnerable dependency. A newer transitive release is not usable merely because it exists: its immediate parent's declared range must admit it. If current parents still constrain the vulnerable major, retain explicit advisory/parent evidence and a daily revisit condition. Do not force incompatible overrides, weaken security policy, downgrade the package manager/lockfile, disable bot coverage or repeatedly rerun the unchanged unresolvable job.
5. Report both outcomes plainly: application CI succeeded, while automated security remediation remains blocked on the evidenced parent constraint. Neither a locally passing build nor enabled bot settings means security coverage is healthy or all vulnerabilities are fixed.
6. Finish failure diagnosis and final report enrichment before sealing the receipt checksum. Keep immutable gate/review logs; append uniquely named postlanding evidence and validate the final receipt after the last update. A previous inventory or detailed snapshot must be labeled as such if it predates the final CI/security observations.

## Squash-merged bot patches: verify source equivalence

Where current authorization explicitly permits a tested Dependabot patch/minor merge followed immediately by an app-version bump:

1. Pin the bot author/app identity, head SHA, dependency-only diff, update type, protection and main-push effects. Run applicable gates at that head and independently review the combined dependency delta plus prepared version bump before merging.
2. Use `gh pr merge --squash --delete-branch --match-head-commit <tested-head>`, never `--admin`; read back the PR and authoritative main to obtain the actual merge SHA.
3. Freeze two expected trees before merging: **current authoritative main plus the exact reviewed bot delta**, then that combined source plus the prepared release bump. When main still equals the bot's tested base, the first tree can equal `<tested-bot-head>^{tree}`. When an earlier verified maintenance batch has advanced main, comparing the squash tree with the old bot-head tree is wrong: it would reject legitimate retained main changes. Verify the actual squash parent equals the reviewed current main and its tree equals the first expected tree; verify the final release candidate equals the second expected tree. Compute expected trees from exact Git blobs/index fixtures or a validated in-memory Git-tree implementation, not filenames alone. Any overlapping/concurrent change requires deliberate reconciliation and renewed gates/review; old bot-head CI does not prove the combined latest-main tree.
4. In the exclusively owned candidate, advance to the verified squash SHA while preserving the prepared manifest-only bump. If a reviewed local copy of the bot-changed file already equals the incoming blob, staging **only that exact path** can permit `git merge --ff-only` while preserving the separate unstaged version bump. Otherwise use a clean owned branch at the squash SHA and deliberately carry the reviewed bump. Resolve overlap without reset/stash/discard. Recompute final hashes, confirm equality to the independently reviewed combined snapshot, and rerun required gates before the bump commit and ordinary non-force push.
5. Recheck remote main before pushing the bump. Concurrent advancement requires recalculating it and repeating applicable gates/review. Record both bot merge and version commit, read back final SHA/version, and reconcile primary losslessly.

This sequence requires the explicit post-batch bump exception; it does not replace normal same-change SemVer requirements elsewhere.

## Resumable closeout: normalize receipts before retiring candidates

Direct-update and bot preparation paths may store candidate metadata differently. A direct candidate can have `candidate` in the fleet receipt while a bot candidate stores it only in its preparation/landing receipt. Do not assume one path's schema applies to every landed project.

- Before **any** cleanup, normalize and validate every landed project's identity, candidate path/branch, base/bot/landed SHA, version, reviewed hash map and gate records from explicit receipts. Verify paths belong to the correct wrapper. Missing metadata is repairable bookkeeping, not a reason to replay a successful merge or push.
- Complete fleet-wide cleanup preflight first. Prove each removable candidate's HEAD equals its verified landed SHA, primary/remote reconciliation succeeded and scoped status is clean. Persist its cleanup record outside the worktree **before** removal; mark completion immediately afterward.
- Make retries phase-aware. An already-retired candidate with verified cleanup evidence is not unlanded work. Resume unfinished verification/receipt phases without another bump, commit, push or destructive operation; preserve failed attempt logs.
- Fixture-test mixed direct-update/bot schemas and interruption after the first removal. A retry must preserve remote history, version bumps, unrelated worktrees and user staging.
- Preserve sealed detailed receipts and checksums. For a smaller delivery receipt, create a separately named compact artifact, link immutable detailed evidence, atomically update the latest receipt, and hash/parse the final delivered bytes. Keep large alert arrays/full API responses externally; retain endpoint status, timestamps, counts, severity totals, bounded samples and evidence paths in the compact receipt. An inaccessible endpoint must not become a synthetic zero count.

## Inspect dependency-query schemas before walking parent chains

`pnpm why --json` shapes vary across declared manager versions. Validate actual JSON before traversing it. One observed pnpm 12 form is an array of `{name, version, path, dependents: [...]}` nodes with `depField`, `deduped` or `circular` markers; older consumer code may expect package-root objects containing `dependencies`/`devDependencies`. An empty result from a mismatched walker is a harness error, not proof that no vulnerable parent path exists. Retain raw output, support the observed schema explicitly, and cross-check parent edges against the lockfile and current registry ranges.

## Keep registry coverage, repair progress and landing completion distinct

A complete manifest sweep is not completed fleet maintenance. Track independent states for registry checked, proposed, compatibility-held, prepared, gates passing, reviewed, landed and activated. Continue feasible repair work under the current authorization; do not relabel an unrun final gate, missing native prerequisite or fixable migration as an external blocker merely to close the job. If execution genuinely ends with unfinished work, explicitly mark source maintenance incomplete and preserve a concrete resumable candidate/diagnosis rather than claiming the fleet is current.

For a large mixed staged/unstaged candidate, preserve its full working delta and staging intent. A separately managed, independently testable package-manager root may be extracted into a fresh latest-main sibling and landed under its own applicable release version after full scoped gates and review. That successful subset does not validate the original broad candidate or justify bumping untouched releases. Record the landed subset so resumption does not repeat its version bump or replay superseded bot work.

After source changes, refresh the bot inventory once during bounded closeout: new security PRs can appear as older ones are merged or closed. Assess newly observed heads and application checks in an append-only supplement, retain the earlier timestamped assessment, and separate missing application CI from failed updater remediation. Bound the observation window rather than chasing an indefinitely changing queue.

## Bot ecosystem coverage: honest N/A versus missing work

A Python project with `dependencies = []`, no build/optional dependency requirements and no Actions workflow has no routine bot version-update target to invent. Conversely, a stdlib application can still maintain third-party GitHub Actions that warrant weekly bounded Actions coverage. An inline `pip install pytest==...` workflow command does not by itself create a supported pip dependency manifest; do not claim pip coverage from it.

Schema validation and isolated tests establish candidate quality, not remote enablement. Verify the default-branch configuration and available settings/check state only after authorized landing. If protection blocks the candidate, report it as **prepared, tested and reviewed, not enabled**. Refresh alert/PR counts after source maintenance when practical, retain API-permission/graph-completeness caveats, and do not infer vulnerability fixes merely from disappearing alerts.

## Close the scoped approval/resumption loop

When John answers a concrete support-floor or compatibility question, preserve the exact scope and conditions in an operational approval receipt and the existing maintenance job. A source compatibility approval does not grant publishing, installation, deployment, restarts or unrelated major migrations. Do not repeatedly ask for an already-approved decision. Resume the preserved candidate only after comparing its complete hash map with the prior clean-install/gate evidence; rerun final applicable gates and require independent review covering the same final map.

After verified source landing and lossless primary reconciliation, record closeout and cleanup eligibility outside the candidate before ordinary non-force retirement. Update both the canonical maintenance receipt and any explicit cron resume pointer: a standing instruction to resume a now-retired worktree can otherwise cause duplicate reconstruction, version bumps or repeated approval questions. Replace that pointer with the verified closeout and a no-replay boundary while preserving unrelated job settings and genuine remaining work. Mark this scoped source transaction complete without relabeling fleet maintenance, absent application CI, separate security remediation or unauthorized runtime activation as complete.
