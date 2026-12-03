# Canonical verification and safe repair replay

## Vitest in server-plugin applications

When a Node/backend test suite inherits a Vite config containing application-server plugins (for example TanStack Start and Nitro), a run can pass its assertions yet also emit CommonJS/ESM startup errors or hang during server shutdown. Inspect the complete output, not just exit code or green test counts.

1. Read package scripts and existing Vite/Vitest configs. Run the canonical package command directly to establish the symptom.
2. For plain backend tests, compare against an isolated config to test whether application plugin startup is responsible. On Linux, `pnpm run test --run --config /dev/null` is a useful diagnostic only when the tests need no aliases, setup files or plugins.
3. If that comparison removes the errors and shutdown hang, and config changes are authorized, give unit tests their own minimal `vitest.config.ts` instead of making the diagnostic bypass the permanent verification recipe:

```ts
import { defineConfig } from 'vitest/config'

// Unit tests must not boot the application server.
export default defineConfig({
  test: { environment: 'node' },
})
```

Preserve any genuinely required aliases, setup files or test plugins. Do not import/merge the application config when its server startup is the cause. Leave application build/dev configuration alone.

4. Rerun `pnpm run test --run` without the bypass, then the established typecheck and diff gate. Confirm all expected tests are discovered and startup/shutdown is clean. This verifies unit tests, not an application build or deployment.
5. If scope forbids config changes, report the isolated passing result and canonical-run warnings separately; do not silently expand a worker's allowlist.

An automated stale-evidence notice warrants one fresh direct canonical run. Repeated notices alone are not proof of a source defect. Actual newly observed errors justify investigation, not repeated unrelated refactoring.

## Maintenance scripts that mutate data

Do not rerun an already committed database repair just to satisfy a generic test tracker. Verify code and results without repeating side effects.

- Resolve the real schema and connection from application code before composing SQL; do not assume unqualified table names resolve correctly.
- Preserve private before-snapshots and exact authorized record identities. Reject stale snapshots, duplicate child rows or identity/assignment mismatches before writing.
- Validate proposed text/enums through repository contracts. Distinguish generated report prose from original user testimony; propose removal only after full bounded review, preserving the original in the private evidence archive.
- Apply only authorized columns in a transaction. Compare deterministic fingerprints of protected measurements, child records, assignments, mileage and unaffected original notes before/after; abort on unexpected drift.
- Read back intended fields inside the transaction, then independently query the canonical store after commit. Report mutation success separately from repository tests.
- If repeat verification is needed, use read-only queries or an explicitly designed dry-run mode. Private one-off repair execution is not automatically covered by the repository unit suite.

## Credential-safe test fixtures

Mock or explicitly supply every credential source a fixture loader can consult, including shared secret files and home-directory fallbacks. An empty temporary project env alone does not isolate production secrets. Assert diagnostic booleans or redacted shapes rather than real credential values: assertion diffs can expose secrets even when application logging is careful.

If a real key appears in test output, stop repeating that output, repair fixture isolation, and disclose the exposure without reproducing the key. Removing a scratch log does not purge conversation/tool history; recommend rotation rather than claiming the secret is safe.
