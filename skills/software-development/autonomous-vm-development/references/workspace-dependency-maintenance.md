# Fleet dependency maintenance and SemVer convergence

For isolated worktree installation, lifecycle hooks, release-age policy checks, sandboxed gates and prepare-only handoffs, use [Isolated dependency-maintenance trials](isolated-dependency-maintenance.md). This reference adds fleet authority, coverage, landing and running-release interpretation; do not duplicate that trial recipe here.

## Authority and scheduling

John authorizes tested daily dependency maintenance to land without PRs, including matching application version/lockfile changes, necessary narrow API/source/config/test migrations, generated package-owned assets, and legitimate project-instruction ownership repairs. This is not permission for unrelated features/refactoring, protection bypasses, publishing, tagging, or production deployments/restarts. Repair compatibility findings and retry unchanged gates instead of treating the first failure as a stopping point. Read current authorization and project rules; a prepare-only delegation remains prepare-only, and push-triggered production activation requires its own scoped authorization.

Keep dependency mutation separate from the read-only drift monitor. Preserve existing schedules/delivery/model settings when editing jobs and read back saved configuration. Creating a schedule is not proof its workload executed successfully.

## Fleet coverage before mutation

1. Discover canonical repos and maintained package-manager roots inside workspace wrappers, including nested packages and independently managed apps. Deduplicate sibling feature worktrees; exclude generated/vendor/runtime/fixture manifests unless maintained release targets. Native operational wrappers need no invented app manifest.
2. Inspect current project policy, authoritative remote/main, manager/version, owning locks, workspace catalogs, overrides and intentional pins. Capture source/status hashes and affected service PID/start identity before mutation without exposing credentials.
3. Check all eligible roots before spending the run on one difficult upgrade. A failing project must not hide the remaining inventory. Dirty primary status, especially legitimate modified/untracked AGENTS.md or CLAUDE.md, is ownership work rather than a blanket blocker. Preserve exact bytes/hashes and staged-versus-unstaged intent, resume or prepare a clean sibling candidate from authoritative main, and integrate owned guidance as tracked source under the matching version bump. Never stash/reset/delete/gitignore it just to manufacture a clean baseline. Resolve actual overlapping edits deliberately; preserve unrelated and unique work. See the lossless reconciliation procedure below.
4. Inspect push effects beyond Actions: commit statuses, deployments and connected release providers matter. A Vercel Production deployment on main is evidence of an integration even with no workflow files. If a push would deploy outside granted scope, hold landing or obtain that authorization; never disable protection/integrations to evade the boundary. Permission-limited hook inspection means UNKNOWN, not no hooks.

Completion: every discovered root is checked, blocked, excluded or UNKNOWN with a concrete reason.

## Read-only policy and canonical inventory audits

A read-only audit is a distinct deliverable, not permission to begin maintenance. Read the supplied inventory **and instruction contents**, follow referenced maintenance docs and inspect actual manifests/workspace patterns/locks/scripts. Do not run installs, gates, lifecycle hooks, source edits, staging, fetches or runtime operations. Use read-only Git with `--no-optional-locks`; write only explicitly authorized report artifacts. Describe inspected commands as future recipes, not executed verification.

- Independently discover manifests within canonical source roots, excluding vendor/generated/runtime trees, and compare with the supplied inventory. Deduplicate sibling worktrees using Git identity. Exclude examples/fixtures unless release targets, but do not exclude maintained test-tooling workspaces merely because their names contain `tests`. Establish each manifest's workspace membership and actual lock owner; an ancestor lock is not sufficient evidence. Record dual locks as an ownership question rather than silently deleting one. Distinguish release versions from internal/tooling versions.
- Establish authoritative remotes from ownership/policy evidence, not the name `origin` or manifest repository URL. An owned `fork` may be authoritative while `origin` is upstream. Distinguish archived, explicitly retired, upstream-only, native/non-npm and operational-wrapper exclusions; a retired service's npm manifest does not authorize reviving it. Date historical archive/permission evidence instead of asserting it is current.
- A `latest` receipt is a mutable pointer, especially during parallel maintenance. Read its timestamp/schema, bind findings to exact bytes/hash and use an existing preserved dated receipt when available. If keys disappear or project aliases change, rediscover the receipt rather than guessing or treating a new run as the requested historical record. Preserve project identity across aliases such as wrapper name versus inner repository name.
- Reconcile historical candidate receipts with current HEAD, staged, unstaged and untracked state. A landed clean candidate is not resumable unlanded work. A failed review followed by unstaged repairs is not approval: preserve both the reviewed index snapshot and later repair/test files, identify the delta, and require final gates plus refreshed hash-bound review. Never replay historical bumps/pushes blindly.
- Recipes must inspect script bodies and output configuration. Avoid dotenv wrappers, `predev` port-killing hooks and defaults that write shared `srv/`. Prefer direct build tools with explicit candidate-local output variables. Include all canonical tests/browser/Storybook/typecheck/build surfaces, manager/version and native prerequisites without executing them. Record documented ncu rejects, supported compiler/peer constraints and release-age exceptions separately; historical holds need rechecking, not permanent exclusions.
- Permission-limited hook visibility is UNKNOWN **landing safety**, not a blocker to permitted isolated preparation. Honor John's PR-free dependency exception while retaining protection, release-automation and production-activation boundaries. A read-only local audit cannot establish current remote deployment safety.

A useful JSON report includes input hashes; scope and execution limits; per-project canonical remote and exclusion evidence; maintained manifest/workspace/catalog/lock/release ownership; policy paths/hashes; documented holds; exact future gate recipes; historical versus live candidate status; prioritized next actions; and unresolved evidence limits. Validate project coverage, root ownership and JSON readability, then return the verifiable report path and a concise findings summary.

## Interpret ncu correctly

```bash
npm exec --yes --package=npm-check-updates -- ncu --version
npm exec --yes --package=npm-check-updates -- ncu \
  --packageFile package.json --dep prod,dev,optional,peer --jsonUpgraded
```

Confirm flags against the installed tool. Use disposable tooling rather than adding a maintenance dependency to every app. Record the actual ncu version.

- Proposals are not tested updates. Depending on scope, ncu may propose a packageManager change: separate toolchain proposals and preserve the declared manager unless independently authorized.
- A dependency declared `latest` may yield no manifest diff while its lockfile is stale. Manifest, resolved-lock, installed-artifact and live-service currency are distinct.
- Preserve local/workspace references and documented pins; an exact spec alone is not proof of a permanent exclusion. A newer prerelease is not a stable upgrade.
- Major upgrades may be attempted but must pass gates; zero-major minor upgrades can break too. Registry failure means UNKNOWN, not up to date.

## Versioning, verification and landing

Bump the actual affected application/release target in the same maintenance commit and synchronize applicable lock metadata. Routine dependency maintenance normally merits an app patch; select minor/major from the app's public-contract impact, not the dependency's version number. Respect independent release packages; do not bump unrelated fixtures, add unnecessary manifests, backfill history or double-bump through release automation.

Use the isolated-trial recipe for installation and gates. Capture a useful unchanged-source baseline with its actual dependency snapshot. Run the complete relevant app/Storybook/browser checks, not just a conveniently passing subset. If scripts were suppressed, distinguish missing required native setup from a real compatibility regression. Verify concrete peers as well as compilation/tests/build; discover the manager's supported inspection command rather than assuming every version supports one CLI.

Independently reproduce material findings or verify their exact logs. Baseline green, candidate failing, harness blocked and untested scope are different outcomes. Under authorized repair scope, implement necessary compatibility migrations with RED/GREEN evidence, retry the exact failing command, and rerun full gates; preserve useful work and never weaken checks. Under prepare-only scope, report migrations without performing them. A missing report/hash inventory is unfinished bookkeeping, not an external technical blocker. Smaller compatible batches can land only when independently verified and must not be described as all-latest completion. Query current registry releases and peer ranges for documented holds on every maintenance run, including packages hidden by ncu reject/target settings; a historical compatibility decision is not a permanent exclusion.

When delegating, assign disjoint projects and explicit mutation/landing boundaries. Perform useful independent baseline or snapshot-bound review work; do not manufacture unrelated calls to wait. Verify child report paths, hashes and claimed side effects yourself.

Before landing, recheck authoritative main. If it advanced, recalculate the version and rerun affected gates/review. Under the dependency-only exception, use an ordinary non-force fast-forward push when policies permit. PR requirements or deployment side effects are blockers, not permission for admin bypass. Read back the exact remote SHA/version, safely synchronize primary and inspect applicable exact-head checks. Retire only proven landed clean maintenance candidates; preserve failed/unique work.

Completion report: per-project checked/prepared/verified/committed/landed/activated states, blockers, coverage limits and one evidence-report path. A candidate version is not a main release; a main release is not proof of the running version. Verify preserved edits and unchanged service identities when no activation was authorized.

## Lossless primary reconciliation and evidence-complete closeout

Before mutation, discover actual report filenames and parse their schema. Do not guess whether metadata uses `base`, `base_sha`, a flat project map or a nested `projects` map. Validate required fields, referenced files, ownership snapshots and authority before entering commit/push phases. Capture each phase's successful effects immediately; after a later exception, read Git/index/remote state back and resume the unfinished phase rather than replaying commit/push blindly.

For owned instruction files that otherwise obstruct a fast-forward:

1. Keep external exact-byte backups, hashes, and initial index/status evidence. Prepare and review the intended committed guidance in the sibling candidate.
2. Immediately before reconciliation, require live primary bytes still match the captured owned snapshot. If the candidate guidance evolved, review the intentional content merge against captured and live bytes; preserve the user's rules and never overwrite new concurrent edits.
3. Materialize only those reviewed instruction blobs in primary, verify byte equality with the incoming commit, and stage only those exact paths. With the index entries matching the incoming blobs, `git merge --ff-only <verified-landed-sha>` can reconcile both modified tracked guidance and newly tracked formerly-untracked guidance. Do not substitute reset/stash/clean.
4. Fixture-test this transaction when changing it. Include both modified CLAUDE.md and untracked AGENTS.md, an unrelated staged edit, and unrelated untracked data; prove their bytes and staged intent survive.
5. Verify primary branch/main SHA, clean scoped state, tracked guidance and preservation of unrelated work. If unrelated work was dirty before, report its preserved state rather than demanding a falsely pristine whole checkout.

Freeze code, generated assets, tests, configs and docs before hash-bound independent review. If review finds another consumer/config entry point, reproduce the failure, add its regression, repair it, rerun affected/full gates and refresh hashes. Reuse a prior review only for byte-identical files; get delta review for changed/new files. A passing intermediate snapshot is not approval of later edits.

After the authorized non-force push, independently verify remote SHA/version and exact-head CI/check/deployment states. Empty check sets mean no observed applicable checks, not CI success. A provider Production success record at the exact SHA establishes deployment status; a redirected HTTP 200 ending on provider sign-in does not establish application health. Inspect final URL/authentication boundaries and describe that limit precisely.

For no-activation scope, compare stable service identity fields discovered from the actual units and, where captured, complete on-disk runtime file SHA-256 and symlink inventories before/after source work. These establish process continuity and filesystem preservation, not loaded-memory revision provenance. Keep source dependency installs separate from runtime builds and activation.

Retire only the landed, clean, proven-redundant maintenance worktree/ref; preserve dirty/unique/failed historical candidates and unrelated features. Keep the original failed-trial receipt as a historical archive, then update the canonical latest receipt or an explicit superseding pointer so later automation cannot revive resolved findings. Final output should give real versions/commit links, passing gates, source-versus-runtime status and one current evidence path—not another 'runs active' handoff when finalization was requested.

## Read-only SemVer convergence

Compare authoritative remote-main version+revision, primary version+revision, built/installed metadata and live process-bound release identity. Apply semantic precedence, not lexicographic order: numeric major/minor/patch, proper prerelease identifiers, stable above its prereleases; build metadata does not affect precedence. Normalize a tag's `v` only according to repo conventions.

The desired production target is the latest authorized release on the authoritative branch, not an unmerged candidate, unrelated upstream tag or biggest registry version. Validate holds/pins against current scoped evidence. Matching versions never override differing SHA/content hashes. Disk manifests, clean source, HTTP200 or an active PID alone do not establish which release was loaded.

Separate confirmed stale runtime, version/revision mismatch, same-version/different-content and missing provenance. Recheck once during a concurrent release; preserve UNKNOWN without live identity proof. Findings do not authorize deployment.
