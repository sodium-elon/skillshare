# Isolated verification and root typing repairs

Use for minimal TypeScript verification-convergence tasks in sibling worktrees, especially Vite/TanStack Start + Nitro + Drizzle projects.

## Evidence-first vertical sequence

1. Inspect live primary HEAD/status and repository instructions. Create the requested sibling worktree from the verified requested base, not another worker's branch. Keep release and primary dependencies untouched.
2. Run the canonical test script and root compiler before edits, capturing complete output and exit codes separately. A test script can exit 0 with all assertions green while still printing a startup exception and shutdown timeout; those symptoms constitute verification RED, not an assertion failure.
3. Isolate the test config first, rerun canonical tests, then repair one compiler root at a time. Save intermediate compiler logs: removing inference failures can reveal genuine contract errors previously masked by `any`.
4. For typing-only repairs, the compiler is the failing executable contract. Runtime preservation guards may legitimately pass BEFORE the fix; label them as characterization coverage, not behavioral RED. Never deliberately break runtime expectations to manufacture a failing test. Incorrect expected metadata counts are fixture errors, not defect reproduction.
5. After the final edit, run canonical tests, root `tsc --noEmit`, and `git diff --check` in the exact candidate. Include untracked new tests/configs in the final SHA-256 manifest. Keep tests/review/commit/release status separate.

## Small dedicated Vitest config

Vitest prefers `vitest.config.ts` over `vite.config.ts`. Avoid importing/merging the app config if the objective is preventing application server plugins from booting. Retain only necessary resolver plugins/aliases, copying actual workspace project paths from the repo rather than assuming aliases from prose documentation:

```ts
import { defineConfig } from "vitest/config"
import tsConfigPaths from "vite-tsconfig-paths"

export default defineConfig({
  plugins: [tsConfigPaths({
    projects: ["./tsconfig.json", "./packages/ui/tsconfig.json"],
  })],
})
```

Confirmed diagnostic pair in the source session: `ReferenceError: module is not defined` during startup, and `close timed out after 10000ms` after tests. Dedicated config removed both without changing the app Vite pipeline. Do not treat that pair as the only possible plugin-contamination signature.

## Minimal typing patterns

- A `Boolean(configuredSchema && condition)` wrapper can lose control-flow narrowing. A direct aliased condition `const useNamedSchema = configuredSchema && configuredSchema.toLowerCase() !== "public"` allows the true branch to narrow the trimmed environment string. Preserve unset/empty/whitespace and case-insensitive `public` behavior.
- A union `PgTableFn<string> | PgTableFn<undefined>` can have incompatible generic overloads. Annotate the common callable as `PgTableFn<string | undefined>` rather than casting whole tables or weakening inferred rows. Keep original columns, indexes, relationships and defaults unchanged.
- A lookup populated from a literal country-code tuple may infer overly narrow Map keys for callers intentionally accepting arbitrary strings. `new Map<string, string>(...)` preserves strict whitelist lookup and unknown-code fallback. Do not normalize case or broaden accepted country behavior incidentally.
- Once inference is restored, series rows may correctly lack stream/play URL properties. Match optional type contracts to existing runtime behavior; avoid route rewrites, unsafe required-property assertions, fabricated data or broad `any` casts. Report these newly exposed fixes explicitly.

## No-DB preservation guards

Use `vi.stubEnv`, `vi.resetModules` and dynamic imports to test each module's environment-dependent initialization. Restore environments and module cache after tests. Import schema/config modules, not an eager database client. Drizzle `getTableConfig` can inspect namespace, table/column metadata, indexes and foreign-key targets without connecting to a DB. Cover unset, blank, whitespace, `public`, mixed-case/trimmed public, and trimmed custom namespaces. Keep country tests for valid English names, unknown codes, lowercase codes and missing values.

## Temporary shared dependencies

Only when authorized, symlink the existing primary dependency directories temporarily, including package-level workspace `node_modules` when needed. Missing package-level links can create spurious component errors, so resolve that before attributing diagnostics to source. Use per-command `pnpm --config.verifyDepsBeforeRun=false ...` only when explicitly allowed; never persist the setting or run an install/purge against the shared tree. Verify exact symlink targets before unlinking; clean them after final verification, including failure cleanup. This verifies against shared installed dependencies, not a fresh dependency installation.

## Scope and handoff

A parent-owned review/release task ends with a tested uncommitted candidate when commits/pushes/builds/deployments are prohibited. Never run a production build merely because an evidence notice suggests one: scripts may write into live `srv`. Repeated verification-only requests require fresh real runs but do not reopen implementation or release scope. Report real output and the exact candidate rather than guessing why an external evidence tracker still says unverified.
