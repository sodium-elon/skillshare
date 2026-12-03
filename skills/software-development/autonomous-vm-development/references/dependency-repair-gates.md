# Dependency repair gate techniques

These are observed compatibility techniques from an IPTV/TanStack maintenance candidate, not instructions to pin future projects to these versions. Recheck registry metadata, installed source, peers, and project configuration each time.

## Minimal migration evidence

- TanStack Start 1.169.7 resolved start-client-core 1.170.39 with `.validator()` rather than the app's `.inputValidator()`. Canonical tests failed at module evaluation, before handlers. Inspect the installed builder implementation/types; migrate all affected call sites without bypassing schemas. A regression can import the real app schema under a DB-module mock, assert the real builder retains it, and test defaults plus invalid input rejection. The completed handler does not expose builder `.options`; inspect builder options before `.handler()`, and parse the schema with its concrete type rather than casting an erased validator union.
- React 19.3.1 renderer plus stale UI peer snapshots for React 19.2.3 caused invalid-hook-call failures in existing SSR component tests. Refresh compatible peer resolutions and inspect the graph; do not mask with fake React mocks or downgrade components. Existing SSR tests provide a good red/green reproduction of singleton consistency.
- TypeScript 7.0.2 failed because baseUrl was removed; latest typescript-eslint 8.73.0 also explicitly threw for TS7, with peers >=4.8.4 <6.1.0. TS6.0.3 was the newest supported stable compiler for that chain. A bounded ~6.0.3 range and NCU per-package patch target were evidence-based exceptions, not arbitrary rollback to the original TS5. Re-evaluate once the lint toolchain supports newer TS.
- Vite 8 provides resolve.tsconfigPaths natively. It replaced vite-tsconfig-paths and its TS5-only transitive peer, in both app and Vitest configs. Remove deprecated baseUrl while preserving relative paths. Verify root AND UI typechecks and existing SSR tests; do not assume native alias resolution is equivalent without running them.
- ESLint 10's preserve-caught-error rule caught loss of Kodi fetch error cause. A mocked failing fetch and mocked DB proved the original cause was lost without making real Kodi/DB calls. Preserve the existing explanatory message and add `{ cause: error }`; test identity of the cause and assert DB calls did not occur. Retain the new lint rule rather than disabling it.
- Remove duplicate manifest declarations only after inspecting intended dependency placement; duplicated router-devtools entries had different ranges and the installed older development copy overrode expectations.

## Reproducible gate shape

A maintenance gate can use Bash `env -i HOME=... PATH=... CI=1` for each tool, verify the manager version, refuse root .env files, run frozen/strict/ignore-scripts install, canonical test:run, local ESLint with --max-warnings 0, root/UI tsc checks, and direct production Vite build with local NITRO_OUTPUT_DIR. Inherited NODE_OPTIONS, DATABASE_URL, KODI_*, VERCEL_* and arbitrary output settings must not leak through. This does not replace filesystem/network isolation when helpers can load profiles themselves.

For pnpm 10.33.0 peer evidence:

```
pnpm install --resolution-only --no-frozen-lockfile --strict-peer-dependencies --ignore-scripts
pnpm install --frozen-lockfile --strict-peer-dependencies --ignore-scripts
```

The first performs peer resolution; the second verifies lock consistency. Record the exact manager and any resulting lock changes. Preserve release-age/build-permission policy.

For NCU ESM projects, .ncurc.cjs can export a target function selecting patch only for an evidence-constrained package and latest for others, pre:false, and explicit rejects for manager and deliberate prerelease chain. Scoped Node globals for mjs/cjs config files are appropriate ESLint configuration; disabling semantic rules is not.

## Deployment evidence and limits

Tracked vercel.json may build via `NITRO_PRESET=vercel pnpm exec vite build` without GitHub Actions. Read GitHub deployments and their statuses to associate exact main SHA, actor vercel[bot], environment Production and success. Check ignored .vercel/project.json read-only if it exists; never inspect or disclose credentials. Distinguish observed environment labels from independently verified dashboard production-branch/promotion settings. Treat main pushes as potentially production-deploying when evidence shows this behavior, even if code changes are documentation-only.

Mitigations to discuss, NOT silently apply: Vercel git.deploymentEnabled per branch, an Ignored Build Step policy, disconnecting the Git integration, or a separately approved release process. Cite current official Vercel docs and state what was not accessible. No local build or metadata lookup authorizes deployment/service mutation.

## Completion failure to avoid

The candidate achieved 95 passing tests, local lint, both typechecks, strict peer re-resolution, frozen install and isolated node-server/Vercel builds, but tool exhaustion occurred before the requested JSON report, every-file hashes, maintenance/Vercel documentation and staging of copied AGENTS.md. Preserve this as a workflow lesson: generate and validate the report incrementally, include untracked intended files in hash inventory, and reserve the last gate pass for the final restored source tree. A passing build is not completion of a multi-artifact handoff.
