# Dependency repair pitfalls: generated output and privacy boundaries

Use alongside isolated-dependency-maintenance.md. These are reusable dependency-repair techniques, including lessons from resuming and completing the AlphaRunner repair. Version observations are compatibility examples, not evergreen exclusions or proof about a future candidate.

## Build output is an input to later gates

An explicit candidate-local build path is necessary but not sufficient. A successful build at `tmp/maintenance-build/output` caused a subsequent unchanged `eslint . --max-warnings=0` to lint bundled dependencies and produce roughly 100,000 findings. TypeScript excluded tmp, but ESLint did not.

Before selecting paths, inspect BOTH lint traversal and TypeScript includes/excludes. Prefer already-ignored generated-output locations with explicit Vite and Nitro paths. Otherwise preserve artifact evidence and relocate or remove ONLY the known candidate-generated output before rerunning the unchanged gate. Never disable source rules or auto-fix generated bundles to achieve green. Distinguish generated contamination from actual source errors. Rebuild the final dependency selection, not just an intermediate stack.

## Preserve security semantics while migrating lint rules

ESLint's newer recommended preserve-caught-error rule can conflict with intentional credential redaction. Subprocess exceptions may retain argv, stdout/stderr, tokens and private responses; parser exceptions may include source excerpts. Attaching the original exception as cause can introduce a security regression even when lint passes.

Keep ordinary internal error chaining intact. At reviewed credential/provider trust boundaries, a small explicit SanitizedError subtype accepting only a public message can encode intentional cause removal without globally disabling a rule. Retain bounded allowlisted exit/signal metadata. Add tests for the boundary and verify no original object/cause, private paths, credential strings or provider payloads escape through message, serialization or diagnostics. Do not introduce a generic maintenance/error framework merely for a dependency bump.

## Small real regression seams

- MSW migration: mock the interception server and mock-mode module; assert the current listener option and single initialization. This proves configuration behavior without starting interception or making requests. Observed MSW 3 used `onUnhandledFrame` in place of `onUnhandledRequest`; verify installed types on each run.
- TanStack registration migration: route import can pull in DB and app components. A narrowly extracted server-function registration, transpiled and evaluated against the actual installed builder in an isolated VM context, can reproduce a removed builder method without executing its handler. Assert the actual installed validator accepts the fixture ID. Keep extraction bounded, assert its result, and do not claim this is end-to-end route testing. Observed migration was `.inputValidator()` to `.validator()`; inspect installed APIs rather than assuming this persists.
- Keep a standalone Vitest config free from TanStack/Nitro application plugins. Configuration startup is not test execution.
- Inspect Sportscoach unit tests before discovery. Installer/protection tests may execute source tools against temporary source/profile fixtures; that does not authorize real installation or live profile writes. Run with read-only external filesystem and network isolation where available.

## Interrupted handoff is not success

Create and update the requested machine-readable report from the start. A command log directory alone is not the promised JSON report. Record all changed/new file hashes, instruction backup hashes, index state and pending gates. Do not claim untracked copied instructions are integrated as tracked contents. A tool-budget stop is not an external technical blocker, and a build from a superseded Nitro choice is not a final build pass.

## Resume to completion, not another discovery pass

When the user explicitly says to finalize and stop investigating solved issues, read the handoff and command recorder, trust established RED/GREEN evidence unless contradicted, and execute the remaining gates. Repair generated contamination and retry unchanged checks instead of stopping on it. Keep no-commit/no-push boundaries. In prepare-only scope, copied AGENTS.md/CLAUDE.md may remain unstaged for the parent; list them explicitly as requiring tracking rather than calling them blockers or claiming integration is complete.

## Remove obsolete adapters before freezing a compiler

An obsolete plugin's peer range is not automatically a reason to hold an old compiler. Inspect whether the host tool now provides the same feature natively. In the observed Vite 8 case, `resolve: { tsconfigPaths: true }` replaced `vite-tsconfig-paths`, removing tsconfck's TS5 peer constraint. TypeScript 6.0.3 fit typescript-eslint 8.73's `>=4.8.4 <6.1.0` peer. The actual TS6 RED was deprecated `baseUrl`; removing it kept already-relative `paths` values valid and went GREEN without `ignoreDeprecations`. Verify current installed APIs/peers, full types and full build; these exact versions are examples, not pins for other projects. Retain a compiler hold only when necessary and tested, with a revisit condition.

Keep regression tests outside file-router-scanned route directories. Relocating a validator test to a normal test directory can eliminate a no-Route build warning without relaxing route generation or lint. Review generated route-tree changes for the same route set, not just a passing build.

## Clean frozen reinstall with policy metadata

A useful offline test needs registry policy metadata as well as tarballs. For isolated installs, use a clean allowlisted environment and candidate-local writable package-manager cache/store (e.g. under `.output`); read-only external filesystems prevent hooks or caches from modifying the primary. Preserve the existing Corepack cache explicitly when using a synthetic HOME, and disable Corepack networking for offline gates. With pnpm versions supporting XDG cache paths, set `XDG_CACHE_HOME` to the candidate cache parent rather than guessing unsupported CLI flags; inspect that version's help.

If offline verification lacks policy metadata, populate only missing metadata through an install with registry networking and the same filesystem/environment protections, unchanged release-age/build policy, and `--frozen-lockfile --ignore-scripts`. Then retry a forced frozen offline reinstall against the populated candidate store. Never use trust-lockfile, release-age exemptions, or policy suppression to paper over cache misses. A forced install may remove node_modules before failing, so do not run tests/builds concurrently with installation. Run the final peer/test/type/lint/build gates after the successful reinstall.

## Verify the report itself

Construct the changed-file list from tracked diff paths plus untracked nonignored paths, excluding empty NUL-split entries from the entire union:

```python
paths = sorted((set(tracked.split('\0')) | set(untracked.split('\0'))) - {''})
```

Parentheses matter: `A | B - {''}` removes the empty entry only from B. That bug can add a phantom directory/null hash even while the report generator exits zero. Assert every reported path is valid, compare the map's path set to Git discovery, and recompute each SHA-256 from the final candidate. For deleted files, represent deletion explicitly rather than reading a directory or inventing a digest. Define any aggregate snapshot hash precisely (e.g. UTF-8 canonical JSON, sorted keys, compact separators, no newline). Re-read the written JSON and independently verify all required exit codes, test totals, map digest, archive digest, referenced logs and instruction hashes before claiming finalization. Leave a stable changed-source archive plus tracked patch for parent review; log earlier failures honestly rather than replacing them with the last successful result.
