# Read-only final review of prepared dependency candidates

Use when another worker provides candidate worktrees, prepared JSON, final diffs, SHA-256 maps, and command result/log records. Verify the artifacts rather than repeating the preparer's claims.

## Boundary

Use `git --no-optional-locks -C <candidate>` for reads. Do not fetch, check out, stage, reset, auto-fix, install into candidates, invoke hooks, push, or activate production. Write only the authorized review report. If the assignment is evidence-only, do not rerun gates. If independent execution is within scope, run only in a sandbox with read-only candidate/host mounts and isolated temporary outputs; never relax the source-write boundary to make a test work. Distinguish recorded canonical gates from independent reruns using alternate cache/config flags. Parent landing authorization does not authorize reviewer mutations.

## Procedure

1. Read repository guidance. Verify local HEAD against prepared base SHA; remote-main freshness remains a landing-phase responsibility.
2. Read the entire staged diff, paging/splitting without omissions. Compare saved final diff byte-for-byte with `git diff --cached`; run cached diff whitespace checks.
3. Enumerate changed paths independently. Compute SHA-256 of every changed file, compare exact path set and hashes with supplied map, and compare worktree bytes with `git show :<path>`. Explicitly handle deletions/renames. Check unstaged/untracked drift and repeat identity/hash checks immediately before report creation.
4. Review added lines/paths for credentials, authenticated URLs, tarball substitutions, conflict markers, unrelated source edits, tracked node_modules, and production output. Pattern scanning supplements full review.
5. Verify patch app bump, manifest/importer equality, preserved scripts/engines/packageManager and policy settings, compatible peers, and justified transitive changes. Compare build permissions, release-age settings/exemptions, patches, overrides, and agent-skill approvals with base.
6. Parse pnpm locks with `yaml.safe_load_all`: locks may have a manager-only document followed by the app document. Both can contain `packages` and `importers`; locate the actual application importer by dependency sections, not merely by presence of `packages`. Inspect policy metadata in every document. Distinguish peer-context rewrites from package upgrades and detect altered integrity metadata for unchanged identities.
7. For MSW updates, compare tracked served worker byte-for-byte with installed `msw/lib/mockServiceWorker.js` and inspect worker-parity test evidence. A regenerated matching worker is legitimate dependency-maintenance scope.
8. Recompute each referenced log hash; verify command, cwd, exit status, actual test totals, canonical pipeline expansion, isolation declaration and output destination. Frozen private-store evidence should include `--frozen-lockfile --ignore-scripts --strict-peer-dependencies`, successful supply-chain checks, and final zero-reuse/all-downloaded progress. This corroborates fresh package content; it alone does not prove every cache/metadata directory started empty.
9. Inspect warnings rather than automatically failing successful canonical gates. Unchanged source/tool/config supports an existing-warning assessment, but only a canonical baseline run demonstrates identical baseline diagnostics. Delegate baseline reproduction to the parent if that is the assigned boundary. Never suppress warnings during review.
10. Check fresh recorded registry peer/publication data for holds and admitted versions. Do not hardcode session-specific TypeScript/Nitro versions or test totals as enduring rules. Scope security claims to staged review and available evidence, not an assertion that the whole graph has no existing advisories.

## Additional verification techniques

- **Evidence semantics:** inspect command/exit code and diagnostic identity, not `red`/`green` filenames. Already-passing characterization, missing-module/import RED (zero executed tests), compiler RED, and behavioral RED are different. Locate the real canonical failure and avoid upgrading evidence into a stronger claim.
- **Mixed historical locks:** establish the maintained manager from current scripts/release metadata and guidance. Preserve dormant legacy locks rather than regenerating every lock found. Validate version fields only where the lock format actually carries root version metadata.
- **Scoped overrides:** independently evaluate the selected version against the parent's original dependency range and unchanged peer ranges. A parent-version-scoped override selecting a compatible version inside that range is not an incompatible-peer override. Record the upstream boundary and revisit condition.
- **Formatting equivalence:** for large formatter diffs, compare parsed AST node kinds, literal values and child order. Exclude positions, comments, parent links, and SourceFile.text (the entire original source); otherwise formatting creates false differences. Keep manual diff inspection for changes outside that equivalence model.
- **Security-sensitive constructors:** a subclass constructor calling only `super(message)` can intentionally discard extra ErrorOptions. The implicit constructor would forward them, retaining a cause. Test cause absence before accepting a formatter/linter's unsafe constructor removal; do not disable rules merely to silence an informational diagnostic.
- **Network-mock migrations:** prove unmatched external traffic is blocked with an actual unmatched-request regression, not just ordinary mocked-provider success. A pre-migration DNS failure in a private network namespace is valid behavioral RED. Server-only MSW setups do not require generating an unrelated browser worker.
- **Read-only reruns when authorized:** isolate credentials/environment and external egress; keep temporary fixture writes in tmpfs. For compatible Vitest versions, `--configLoader native --no-cache` avoids config bundling/cache writes. Enable loopback only inside the private user/network namespace when local HTTP fixtures need it (Bubblewrap may require namespace uid/gid 0 plus CAP_NET_ADMIN). Verify source/index identity again afterward. If hiding a credential directory also hides a tool's launcher target, read-only mount just that tool package into an isolated temporary path rather than exposing the whole credential directory.
- **Large logs:** hash full bytes but bound displayed lines and individual line lengths. Negative tests may print multi-megabyte request bodies; printing entire logs can drown out the actual failure. Extract the failure identity and final summary without claiming omitted content was manually read.
- **Remote uncertainty:** non-admin 404s for webhook/security settings mean UNKNOWN, not zero/disabled. No observed deployment is weaker than proving no possible external activation. Keep fresh-main rechecks in the parent's landing phase.

## Output

Use the requested schema, commonly `reviews: [{project, passed, blocking_findings, security, logic, hashes, ...}]`. Record independently computed hashes, evidence references, blocking findings separately from nonblocking warnings, and any missing evidence. Do not invent results.

Create a requested no-overwrite report with `O_CREAT | O_EXCL`, flush/fsync, make it read-only (0444), reread/parse it and compute its digest. Read-only is **not tamper-proof immutable**: the owner can change permissions, and ordinary writable result/log files are not filesystem-enforced immutable even if described that way. Record this caveat without changing source evidence permissions.

Final response: concise verdict, material caveats, exact report path, and confirmation no repository/index/external mutations occurred.
