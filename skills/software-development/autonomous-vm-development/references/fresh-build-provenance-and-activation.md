# Fresh-build provenance and consumer activation

Use when a drift repair has canonical source but lacks reliable deployment evidence, or installed gateway files cannot yet be shown to be active. This is a bounded release/evidence recipe, not a new deployment framework.

## 1. Establish what needs repairing

- Refresh the selected authority, clean checkout, relevant service unit, actual process cwd/entrypoint and current artifact roots. A user's selected fork remains authoritative even if `origin` names upstream.
- Separate confirmed source/artifact mismatch from missing provenance. A stale receipt alone does not identify which source produced the running artifact.
- Compiled apps need their actual production build. Direct-source/editable Python services need source/install/interpreter/dependency evidence, not a fictional application build. Vendor database/cache installations need binary/package and launcher identities, not an invented application Git history.
- Do not broaden provenance reconciliation into arbitrary dependency upgrades, UI changes, or infrastructure scaffolding. If an optional gate reveals unrelated baseline errors, identify them explicitly. Necessary verification-harness repairs should be isolated and tested before source promotion.

## 2. Protect the last working artifact

Before activation, test external runtime-package resolution and inert imports from the emitted server location. A build plus no-database SSR 404 can pass while a data-backed route's external driver is absent. Require the output entrypoint to exist first: `createRequire()` from a nonexistent output can silently resolve a package from ancestor checkout `node_modules`, giving false packaging proof. Resolve real paths and require the imported package to remain inside the emitted artifact; copy/relocate the complete artifact away from checkout ancestors and repeat inert driver and actual emitted consumer-chunk imports. Symlinks must remain inside that relocated scope. After activation, exercise the actual read-only homepage/data-backed route and inspect a real browser, not just a negative 404 route; avoid writes/imports and do not read production data solely to test packaging. Keep review guards fail-stop and invalidate current convergence receipts when a later probe finds a defect or source advances. See [packed-runtime release gates](packed-runtime-release-gates.md) for conditional dotenv/MSW/Nitro repairs, inert ESM driver probes, and interrupted-closeout discipline.

Read package scripts and output configuration before building: writing into `srv/` is already a production effect.

Where supported, override only the output destination for a preflight build, using a unique path outside the live tree. For example, a Vite/Nitro project may support:

```bash
NITRO_OUTPUT_DIR=../main-release-preflight-<verified-sha> pnpm run build:prod
```

Verify the configured producer really honored that path and emitted a nonempty expected entrypoint. Do not assume every project supports this variable.

Keep the prior successful output and metadata outside active discovery/build roots. Check available disk space before copying large trees; preserve symlinks and any runtime-data boundaries deliberately. Replace live output only after replacement compilation succeeds. Use the established deployment command if it owns production build/install/restart. In particular, a successful staging build does not replace a project's canonical deploy operation; do not point a deploy command at staging if its subsequent health/restart clauses still target old live output.

A project requiring canonical `pnpm deploy` can receive an isolated preflight plus old-output backup, followed by that exact deploy command from final main. Do not replace the settled command with a bespoke deployment system. Preserve a failed command's logs and the rollback material; never claim its restart clause executed without observing it.

## 3. Write evidence only after actual emission and activation

Before and after the build, recheck clean source HEAD against directly verified release main. A concurrent source change invalidates the assumed build identity and requires bounded refresh/rebuild, not an optimistic receipt.

A useful receipt outside the canonical source tree records:

- Selected repository/remote and exact source/release SHA.
- Actual build/deploy command, including a staging-output override when used.
- Declared artifact root and relative-path SHA256 manifest of the complete emitted scope; account for additions/removals and symlinks, not just shared files.
- Lockfile digest and explicitly inspected external runtime dependency roots, if any. A lockfile hash is not proof of installed dependency bytes.
- Observation time, exact unit, new PID/start time, cwd/entrypoint and successful readiness checks.
- Test/lint/typecheck results and genuine warning/skip limits.
- Explicit remaining limits: mutable runtime assets may change; emitted-tree coverage does not certify arbitrary process-memory, OS, external-service behavior or physical playback.

Preserve old receipts instead of silently overwriting forensic evidence. Read back the new JSON and recompute declared hashes against delivered files. Never stamp today's source SHA onto an older artifact merely to remove an audit warning.

Use bounded readiness retries for expected startup connection refusal and report the eventual observed response. Check local upstream before public routing. A public HTTP 200 alone may reflect a proxy/cache or wrong project; correlate it with known routing and the intended process. Health/capabilities checks and mocked provider tests do not prove a real image generation or speaker result.

## 4. Classify verification output honestly

Green assertion totals plus startup exceptions or a shutdown hang are not a clean test run. A small dedicated Vitest config can isolate unit tests from application Vite/Nitro boot while retaining aliases. Prove the canonical command then exits cleanly; do not suppress application errors by hiding tests.

Record warnings separately from failures. Existing Storybook service-worker version warnings should not be called a pristine run, but they also do not automatically authorize an unrelated dependency/asset update. Keep tests, typechecking, build and external readiness as separate evidence, especially when a shell `&&` chain stops early.

## 5. Activation is a separate deliverable

Before installing a gateway plugin, identify the exact consumer profile and ensure the authorized activation path is available. Keep tests, scoped installation and service control separately observable; do not bundle a long verification/install sequence into a control command whose pre-execution rejection would leave all earlier effects uncertain.

If service control is rejected:
1. Determine the actual command target, current gateway identity and the denial's scope using permitted read-only inspection.
2. Do not retry through an alternate script, scheduler, API or process wrapper to defeat the block.
3. Verify whether anything actually ran before changing the next step. A rejected compound call is not evidence of completed tests or installation.
4. Independently permitted file work may continue when the denial does not pause that scope, but report disk-installed versus running-loaded state accurately.
5. Name the specific activation still needed and resume its verification only after an authorized external action or supported unblocked path is actually observed.

This is an execution-boundary rule, not a durable claim that gateway restarts are generally unavailable. A fresh CLI showing an enabled plugin verifies discovery/configuration in that CLI process; it does not prove an older long-running gateway loaded the replacement bytes. After real activation, recheck installed hashes because shutdown hooks or concurrent writers may alter them.

## 6. Rebaseline after external activation and refresh bounded receipts

A user-performed reboot can resolve an old mapped-executable or plugin-activation gap without any agent service-control action. Reinspect the real service PID/start time, cwd, mapped executable, installed files and current readiness first. Attribute activation to the observed reboot, not to this agent. Do not preserve a superseded “restart blocked” label as a current fact or restart again just for proof.

For a supported Hermes API server, consult current authoritative documentation, identify the listener belonging to the target gateway, and keep credentials inside the request process without printing tokens or complete environment files. Authenticated `GET /health/detailed` can bind readiness to an actual PID; `GET /v1/toolsets` can show an enabled/configured native plugin and its registered tools. Normalize documented response wrappers before selecting rows: the toolset collection may be a list or a collection inside an object, not an iterable of row dictionaries at the top level. Require the expected toolset/tool identity and read back the saved evidence. An exception before the write means there is no receipt, even if later shell clauses returned zero.

This is an in-process capability/registration observation, not a hook execution, policy turn, authorized dispatch or physical speaker test. It does not by itself establish exact imported module bytes. Combine it with source/installed hashes and process timing, state the remaining limits, and do not manufacture an audible test or agent turn merely to claim stronger activation.

Refresh operational receipts by runtime class:

- **Compiled application:** verified clean release main, real frozen install/build, complete emitted-tree membership and hashes, lock digest, actual consumer activation and bounded readiness. A new candidate preflight is not a final-main production build. When safe and inexpensive, compare live output membership/hashes before and after preflight to prove it did not replace production.
- **Direct-source Python service:** release-main blobs equal declared source files, actual unit/entrypoint/cwd/interpreter identity, and a read-only service-specific probe. Do not invent a compiled bundle or certify the whole standard library/heap.
- **Timer/oneshot:** latest real execution time, argv, exit status, correlated journal and timer state. Read existing evidence; do not rerun data generation or a repair-capable boot validator merely to fill metadata. A new successful boot run supersedes an old failure as current readiness while preserving its history.
- **Vendor database/cache:** recheck declared binary/package, unit/launcher, mapped executable and current PID. Preserve earlier version-probe timestamps unless the version command was actually rerun. Missing Git application-build provenance is not a reason to rebuild a healthy vendor service.

Back up prior receipts, validate the whole intended batch before writing, then read back every changed artifact. Name the latest receipt that supersedes a historical PID; do not silently reinterpret old observations as current. A lock hash does not attest installed dependency bytes, and arbitrary process-memory UNKNOWN is not deterministic deployed drift.

## 7. Rebind a valid release without inventing a new build

An old receipt can still correctly identify artifact bytes while its PID observation is historical. A bounded refresh is appropriate when the original declared tree remains byte-identical and the current consumer actually runs that tree:

1. Preserve the original receipt. Recheck complete declared membership/hashes, not only the entrypoint. Inspect symlinks and any explicitly declared external runtime roots; retain limits for undeclared dependencies.
2. Identify current unit/MainPID/start time, actual cwd and argv. Verify the mapped executable separately from its pathname; compare to the trusted runtime when that baseline exists. A pathname or on-disk repair alone does not attest an older mapping.
3. Trace a wrapper launcher to the compiled entry. For a static import, inspect the real launcher and fingerprint both it and the imported entry. Do not assume the first `.mjs` argv is inside the emitted tree, and do not generalize a literal-import check to arbitrary dynamic loading.
4. Bind local readiness to the intended process, for example using its listening socket plus the known endpoint. Check public routing separately where appropriate. These are read-only observations, not grounds for a restart, provider inference or data mutation.
5. Keep original build SHA/time and add a separately timestamped current-runtime observation. When current source differs, inspect the actual delta: guidance/tests-only changes may leave the attested application valid. Never infer that classification from commit titles, and never stamp a new compiled-build identity onto unchanged old output.
6. For editable services, prove each declared source/data/launcher/lock input against current main blobs before claiming source equivalence. Include data outside the package directory. If the repository also builds a JS distribution, retain a separate emitted-tree manifest; do not overwrite the Python service receipt with unrelated JS artifacts.
7. Refresh the established active receipt consumed by monitoring, or explicitly identify its successor. A second new receipt does not automatically retire an old pending-CI label or historical PID in the established file. Retain backups and truthful limits; do not alter notification fingerprints to hide findings.

Collect and validate the intended batch before writing. If implementation writes per project, report partial writes accurately and verify each after an interruption; a failed aggregate report is not proof that earlier individual updates did not happen. Read back every claimed artifact.

## 8. Generated-cache lint and actual browser proof

If full lint fails only in a clearly identified generated, Git-ignored build tree, inspect its ownership and confirm it contains no tracked source or live runtime. Within authorized cleanup scope, preserve that exact cache outside the checkout and rerun the FULL canonical lint gate. This differs from excluding uncertain one-off scripts or persistently weakening lint configuration. If cleanup is not authorized, report the full failure and label any narrowed source-only result honestly.

SSR HTTP 200 is not hydration or interaction proof. Inspect browser console errors and exercise a harmless client interaction such as sorting/filtering. Observe the changed control/state/URL; a retained temporary window marker can distinguish client routing from a full reload when relevant. Do not infer that ordinary navigation is client-side merely because the page renders. Avoid playback, imports and write actions for a smoke test.

Keep direct upstream, reverse-proxy and public-edge results separate. If an ordinary HTTP client is denied, a bounded retry with a standard browser user agent or actual browser can characterize client-dependent behavior. Record both observations; do not call the service universally unreachable or universally healthy from one result, and do not bypass authentication/challenges.

## 9. Exact handles in checkpoints

Copy complete hashes, run IDs and archive handles from actual Git/API results or read-back receipts. A short commit prefix cannot supply the missing suffix; an approximate clock cannot supply a backup filename. Compacted tool summaries and an exit code may omit the needed value—retrieve it rather than filling in a plausible string. Validate report paths exist and identifiers match their authoritative source before finalizing. Correct an inaccurate checkpoint using verified values and preserve the actual limits; operational notes are not exempt from evidence standards.

## 10. Handle changed scratch state without false attribution

An earlier lint failure may cite Git-ignored one-off scripts that are absent during the next pass. Reinspect exact paths before moving/deleting them. An archival assertion failure should trigger diagnosis, not force cleanup or retrospective claims that this agent removed them.

Rerun the real canonical gate against current state. If it passes, report fresh success and state that the old artifacts were already absent when checked; do not invent their owner or cleanup history. Where uncertain mutation scripts remain, preserve them outside active source rather than executing them or deleting their evidence.

Clean up only task-created preflight outputs after final deployment/readback succeeds. Verify the exact path is the expected generated staging tree, not a symlink or live/runtime-data directory. Keep deliberate rollback archives distinct from disposable preflight output.
