# Dependency migration verification: fresh graphs, runtime contracts, reviews

Use with dependency-maintenance gate integrity. These recipes came from a multi-workspace maintenance run; observed dependency versions are not permanent pins. Re-query registries, peers and engines each run. An interrupted candidate is not a completed migration.

## Fresh npm workspace verification

A successful `npm ci` or strict install alone does not prove the installed workspace graph satisfies the manifests.

1. Identify the actual workspace members and independent package-manager roots. Keep independent documentation/bridge/sidecar locks separate.
2. Preserve useful inherited candidate artifacts externally. For a genuinely fresh trial, archive workspace-local `node_modules` as well as the root tree; removing only the root can leave stale nested installations.
3. Preserve any inspected, candidate-private native prerequisite caches separately. Do not bind an installed service/runtime writable.
4. Run the declared manager's frozen install with the existing peer/security/script policies. Inspect `npm ls --all --json`, its exit code and relevant lock records afterwards. Treat invalid installed versions as a failed gate even if installation returned zero.
5. First try a narrow explicit update or dedupe after verifying published constraints. If stale lock resolutions persist, preserve the prior lock externally and regenerate from unchanged intended manifests with strict peers. Compare the complete resulting graph and diff; do not use legacy-peer flags, unsafe overrides or manual lock edits to manufacture a pass.
6. A fresh resolution may reveal a previously hidden real peer incompatibility. Query the consumer's current published peers, select the highest supported stable release, and record a narrow tested constraint plus revisit condition. Do not blindly retain a hold across unrelated workspaces.
7. Repeat the clean frozen install, installed-graph validation and full applicable gates on the final lock. Restore/rebuild only inspected private native prerequisites needed for those gates.

Evidence from the run: a workspace manifest required a newer React Query patch while the old lock and installed tree retained the prior patch. Repeated install/update commands returned success; `npm ls` exposed the invalid graph. Fresh strict resolution then exposed a separate ESLint React-plugin peer ceiling. Both were repaired, rather than accepting the earlier successful exit codes.

## Runtime floor is a cross-platform public contract

When updated runtime dependencies require a higher Node floor:

- Check whether the project actually promises the old runtime, rather than assuming a dependency major makes the application major.
- Either choose the highest supported release consistent with the existing contract, or explicitly migrate that contract and select the appropriate application version. Keep independently versioned releases independent; a JavaScript source version is not automatically the Python or running-service version.
- Search executable installers, bootstrap paths, runtime probes, diagnostics and documentation for the old floor. Updating `package.json.engines` alone can leave installers accepting an unsupported runtime.
- Keep matching lock metadata and native installer release versions synchronized where applicable.
- Add a regression comparing each installer's version guard against the declared root engine floor. Cover rejected versions just below the boundary, the exact boundary, subsequent patches/majors and malformed input.
- Extract and execute only the pure Bash/PowerShell guard functions. Never run/source the entire installer merely to test a version predicate.

In this run, independent review found Bash and PowerShell guards still accepting the previous Node floor after the manifest contract changed. A fresh fix context added tests first: both real helpers failed RED, then passed GREEN after minimal guard/message changes. The full candidate still required revalidation and final review after later test edits; earlier green gates did not establish completion.

### Testing an optional cross-platform interpreter

Use a verified existing interpreter when available. If authorized, an official portable release can be placed in a private test-tool directory, verified against upstream SHA256, then run noninteractively without profiles. Official checksum text may carry a UTF-16 BOM; decode the declared encoding before parsing the filename/hash pair. Never skip checksum verification because decoding failed.

An explicit test-only executable path makes the interpreter selectable without installing it globally. In an isolated gate, expose only that tool directory read-only and keep production homes, profiles and credentials hidden. Application tests remain network-isolated. Execute the actual PowerShell predicate, not a JavaScript translation presented as PowerShell coverage.

A platform-specific skip is appropriate only when the optional interpreter is genuinely absent on a non-native platform. Check an explicit missing-executable error such as `ENOENT`; permission errors, startup failures and failures of an explicitly requested executable must fail. Maintenance evidence must distinguish actual interpreter execution from skipped CI coverage.

## Independent review must bind to final bytes

Freeze the exact staged file set and SHA256 map, and retain the full diff externally. Require independent review of security, logic, manifest/lock consistency, installer/public-contract implications and test integrity. A hash-match verdict is not a build or deployment verdict.

- Continue useful independent work after dispatching a background reviewer; do not poll it or mistake an unreturned review for approval.
- If a bounded synchronous review is needed, discover and verify an available authenticated review CLI first. Use a fresh review context with read-only permissions, explicit scope, a timeout that bounds descendants, and no commit/push/install/deployment permission. This is a general execution option, not a claim that background reviews are broken.
- Supply an explicit JSON output schema when automation expects an exact hash-map shape. Otherwise an agent can legitimately return aggregate hash statistics that fail the controller's parser despite describing the same files.
- Read back the review artifact and verify its contents and hashes yourself. Never merely trust a subagent's statement that it wrote or reviewed something.
- A review finding goes to a fresh fix context, with real RED/GREEN coverage. Then inspect the fix, rerun exact failing and full applicable gates, refresh hashes and obtain review of the new final snapshot.
- Even type-only, portability or formatting edits after the reviewed snapshot require renewed binding to those bytes. Do not land while final validation/review is pending.

## Budgeted fleet closeout

Complete registry coverage first, then close out small validated projects before expanding a large multi-surface candidate. Reserve calls for review, hook validation, remote recheck, commit/push read-back, primary reconciliation and lock release. Store compact report summaries and external immutable logs rather than repeatedly loading huge reports into context.

At interruption, preserve candidates and report landed commit links separately from unmerged work, exact remaining gates/review, unknown or blocked coverage, and pending production activation. Never equate source landing with a new running version. A report that accurately says partial is preferable to a fabricated fleet-complete result.
