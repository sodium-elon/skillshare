# Native bundler dependency repair and final-snapshot evidence

Observed in a Saveatrip dependency candidate. Version numbers below explain the diagnosis, not a standing instruction to pin other projects. Re-read installed code and registry metadata before applying.

## Misleading callback errors can be a native ABI mismatch

Vite 8.3.8 / Rolldown 1.2.19 failed while bundling config with:

```
sourcemapPathTransform option: The function returned `object`, but expected `string`.
```

Rank and falsify these hypotheses before changing dependencies:

1. The callback actually returns the wrong type: inspect the installed Vite callback and Rolldown wrapper.
2. JS/native binding mismatch or ancestor fallback: resolve from the actual calling module, inspect binding package version, enforce native version checking.
3. App plugin/config interaction: reproduce with a trivial config or direct Rolldown generate with inline sourcemaps.
4. Sandbox-specific behavior: run the same minimal probe with a scrubbed environment outside and inside the namespace, keeping inputs/versions constant.
5. Upstream defect: only after clean installation, matching ABI and minimal repro still fail.

The installed Vite callback returned a string. Rolldown's newer JS wrapper batched source paths and returned an array to native code. A stale Linux binding 1.1.4 silently loaded from an ancestor expected the older scalar callback ABI. The scalar native callback supplied a string that the newer JS wrapper iterated character-by-character; the returned array then produced the misleading object/string error. This explained both the error and the diagnostic probe output.

Resolve from real module entries, not lexical symlink/package paths:

```js
import { createRequire } from 'node:module'
const appRequire = createRequire(new URL('./package.json', import.meta.url))
const viteRequire = createRequire(appRequire.resolve('vite'))
const rolldownEntry = viteRequire.resolve('rolldown')
const rolldownRequire = createRequire(rolldownEntry)
console.log(rolldownEntry)
console.log(rolldownRequire.resolve('@rolldown/binding-linux-x64-gnu'))
console.log(rolldownRequire('@rolldown/binding-linux-x64-gnu/package.json').version)
```

The Linux binding example applies only to that platform/libc. Use the actual loader for other hosts. `NAPI_RS_ENFORCE_VERSION_CHECK=1` exposed the mismatch. The lock snapshot contained only an Android optional binding; that static finding alone did not establish the cause, but runtime ancestor resolution did.

Fresh resolution restored all appropriate optional binding records and a matching Linux 1.2.19 package. A minimal callback probe then passed without changing Vite/Rolldown. Preserve this distinction: missing optional records, successful import, and correct native ABI are three different assertions.

## Clean means isolated dependencies AND store

- `pnpm install --force` or `--fix-lockfile` against an existing installation may report up-to-date without repairing incomplete optional snapshots. Back up the lock outside the checkout, perform fresh resolution when evidence warrants it, and review transitive changes.
- Then prove reproducibility with an empty `node_modules` and a separate empty `--store-dir`, using frozen, strict-peer and ignore-scripts flags. Record install exit codes at execution time.
- Preserve that store choice in subsequent pnpm invocations, e.g. `npm_config_store_dir=<private-store>`, so manager dependency-status checks do not switch/reinstall stores. Direct local binaries are useful diagnostic A/B commands; label them as equivalent gates, not as commands you did not execute.
- Move old dependency backups OUTSIDE the checkout before running formatters. A renamed `node_modules.old` is not necessarily ignored; formatter traversal can mutate dependencies or hardlinked store content. If this happens, discard suspect test dependencies and reinstall from a fresh private store before trusting gates. Do not claim shared-store integrity without evidence.
- Compare workspace release-age exclusions and build permissions after every install. Automatic exclusions must not become policy changes by accident. Distinguish harmless YAML quote formatting from semantic policy edits.

## API and component migration regressions

For observed MSW 3.0.7, `onUnhandledRequest` became `onUnhandledFrame`. Update browser bootstrap, server initializer and Storybook preview together; preserve warn versus bypass intent. Regenerate the public worker using the installed MSW CLI. A byte-parity test against `require.resolve('msw/mockServiceWorker.js')` guards future worker drift.

Spy on the real server listen call to assert the option contract, verify it starts once and stays off outside mock mode, and issue a request to a handled `.invalid` endpoint under blocked egress. That proves mocking without external API access. MSW 3 also throws on close while already disabled: guard lifecycle state and set the listening flag only after successful listen, resetting after close. Keep RED/GREEN receipts; do not merely rename a type-erroring option and assume runtime behavior.

Biome's component-factory rule caught Calendar components created on every render. Hoist them to module scope rather than disabling the rule. A locale captured by the old closure can be read in a stable DayButton adapter through `useDayPicker().dayPickerProps.locale`. Test component identity across parent renders and localized rendered data attributes. Preserve caller component overrides and existing markup.

## Consumer/config entry points are separate migration targets

A root application build can pass while Storybook is broken. Before removing a path-resolution plugin or upgrading a mocking library, enumerate all actual consumers: app Vite config, Vitest config, Storybook's explicitly selected Vite config and preview, browser bootstrap, server mock setup, and tracked worker asset. Search imports and config-selection wiring, not just manifest declarations.

For Vite's native TypeScript-path migration, exercise the separate Storybook config with real `loadConfigFromFile`, assert `resolve.tsconfigPaths`, and demonstrate RED while it still references the removed plugin. Apply the equivalent native configuration there, demonstrate GREEN, and run an isolated static Storybook build as well as app gates. Do not restore an obsolete dependency merely to mask an unmigrated consumer. Use current installed APIs; these observations are not permanent version pins.

After any MSW upgrade, compare the served worker bytes with the asset shipped by the installed version and regenerate through that version's CLI. Successful server-mock tests do not prove browser-worker protocol compatibility. Keep the parity regression in the canonical suite.

A narrow compatibility exception is preferable to an unsafe broad downgrade: the pinned Nitro 3.0.260610-beta selects unstorage 2.0.0-alpha.7, which declares optional ioredis `^5.9.3`. Because this app explicitly supplies the peer, ioredis 6 is incompatible. Keeping supported ioredis `^5.11.1` was justified while preserving the required Nitro pin. Newer unstorage prereleases existing is not authorization to override Nitro's exact chain. Revisit against current upstream metadata when that pin can legitimately change.

## Sandbox and handoff discipline

Full Storybook browser tests need local loopback even when external network is blocked. In a user/network namespace, enabling only `lo` with namespace-scoped CAP_NET_ADMIN permits local test fixtures without external egress. Keep application environment profiles masked, use a clean environment, and set private browser-cache and Nitro/Vite output directories. Download matching Playwright browsers during setup, not by substituting an older revision or suppressing launch failures.

Create the required JSON report EARLY as an incomplete receipt; append exact command, exit code, log, environment and artifact evidence as each gate finishes. Reserve time/tool budget for:

1. Durable repo instructions and regression tests BEFORE final gates.
2. Generated-file review (TanStack can reorder route-tree output during build).
3. Final lint/typechecks/canonical unit+browser tests and isolated build on the intended snapshot.
4. Hash inventory including tracked modifications AND intended untracked additions; ensure report paths exist and JSON parses.
5. Final dirty-state and authority check: no commit/push/deploy/restart unless separately requested.

Passing intermediate app/tests/build commands do not complete a final-snapshot handoff when instructions were added later or required JSON/hashes are still missing. Assemble receipts incrementally and reserve finalization budget; after the last intended source/config/test/doc edit, rerun the applicable gates and bind independent review to those exact bytes. On continuation, reuse verified prior evidence for unchanged files, finish missing bookkeeping, and carry existing authorization through publication/read-back and scoped cleanup rather than returning another partial status.
