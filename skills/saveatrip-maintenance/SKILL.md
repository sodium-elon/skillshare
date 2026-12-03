---

name: saveatrip-maintenance
description: Maintain the saveatrip repo (johnroma/saveatrip) per its repository-owned rules — dependency updates, isolated verification gates, release authority, version bumps, and product/architecture guardrails. Use for any work in that repo, especially dependency upgrades, repair patches, and verification runs.
---

# Saveatrip Maintenance

Applies to work in `/home/john/projects/saveatrip.workspace/saveatrip` (GitHub `johnroma/saveatrip`, TanStack Start + Vite, Drizzle/PostgreSQL, Nitro server outside the repo). The repo owns durable guidance in `AGENTS.md` and `memory.md`; this skill is the distilled operational version. **If this skill and the repo files conflict, the repo files win — update this skill to match.**

## Release authority & scope

- Follow `/home/john/projects/STRUCTURE.md` for SemVer and workspace policy.
- Every landed maintenance change includes the applicable app version bump.
- John authorizes _tested_ dependency maintenance and narrow compatibility repairs to land without a PR. Unrelated changes and production activation require separate authorization.
- Recheck documented compatibility holds against current registry releases and peer ranges; do not treat documented ignores as permanent.
- Pre-push hooks run non-mutating type/lint checks on every branch. Never use `@{push}` as a prerequisite for checks on a new maintenance branch. Run `pnpm lint:fix` explicitly before freezing the reviewed snapshot — not during push.

## Dependency update rules

- Preserve `packageManager` (`pnpm@11.9.0`) and the explicit Nitro prerelease pin unless an independently verified compatibility requirement authorizes changing them. Do not adopt unrelated prereleases or override incompatible peers.
- Preserve `pnpm-workspace.yaml` build permissions and release-age exclusions. pnpm can auto-add exclusions during install: inspect the diff after **every** resolution/install and remove unintended additions. Biome formatting changes are fine; policy changes are not.
- `ioredis` stays on `^5.11.1` deliberately: Nitro `3.0.260610-beta` pins `unstorage 2.0.0-alpha.7`, whose optional ioredis peer is `^5.9.3` — the app supplies that peer, so ioredis 6 is incompatible. Do not hide the mismatch with peer overrides or adopt an unrelated unstorage prerelease.
- A native bundler needs a matching native binding. Known trap: Rolldown 1.2.19 plus a parent-visible 1.1.4 Linux binding can fail with `sourcemapPathTransform` returning an object. Diagnose via `createRequire` from the **resolved Vite entry**, then the **resolved Rolldown entry** — not from the repo root. Set `NAPI_RS_ENFORCE_VERSION_CHECK=1`. Check optional deps in both package records and lockfile snapshots; don't attribute ABI errors to the sandbox or downgrade Vite before a clean-install test.
- Keep old dependency directories outside the checkout (formatters may traverse them). Never format dependencies or reuse mutated store contents. A clean frozen install into an empty `node_modules` with a separate empty `--store-dir` is the reproducibility check; `--fix-lockfile`/`--force` against an existing install is not equivalent to fresh resolution.
- On MSW updates, migrate browser, server and Storybook startup options together (MSW 3 uses `onUnhandledFrame`) and run `pnpm exec msw init public --save`. Commit the matching generated worker. Keep dev/server warning behavior and Storybook bypass behavior; tests must not require external requests.
- Hoist React custom components instead of disabling hook/component rules. Read dynamic values such as calendar locale through the supported DayPicker context so hoisting preserves behavior and component identity.

## Required verification (dependency changes)

Use an isolated worktree, clean environment and outputs. Do **not** load real `../env-profiles/*.env`, contact production databases/APIs, write shared `srv/`, or run `pnpm deploy` / `pnpm build:prod` for dependency verification.

1. Resolve with `pnpm install --ignore-scripts --strict-peer-dependencies`; review manifest, lockfile and policy diffs. If an incomplete lockfile needs fresh resolution, keep a backup outside the checkout and regenerate.
2. In an empty `node_modules`: `pnpm install --frozen-lockfile --ignore-scripts --strict-peer-dependencies` with a private empty `--store-dir`. Keep that same store configuration for subsequent pnpm commands to avoid pnpm's automatic reinstall/store switch.
3. Run `pnpm peers check`, `pnpm lint`, `pnpm typecheck`, `pnpm typecheck:storybook`, and **`pnpm test`** (canonical config = unit **and** Storybook browser tests; unit-only is not the final gate). If needed: `PLAYWRIGHT_BROWSERS_PATH=<private-cache> pnpm exec playwright install chromium`, then use that cache during tests. Do not reuse a different browser revision or suppress launch errors.
4. Build with `pnpm exec vite build --mode dependency-repair --outDir <private-dir>` and `NITRO_OUTPUT_DIR=<private-dir>`, no app env files loaded. In a network namespace enable only loopback for browser tests/local fixtures; external egress must stay unavailable. Inspect build artifacts and logs.
5. Review generator changes (`src/routeTree.gen.ts` is TanStack-generated), rerun gates on the final snapshot, and record exact commands, exit codes, logs and SHA-256 hashes. Bump the app patch version for maintenance. Do not commit, push, deploy or restart unless separately authorized.

Keep these regressions alive with future dependency updates: `src/toolchain.test.ts` (minimal config bundling, worker version parity), `src/mocks/setup.test.ts` (MSW API/lifecycle, no external network), `src/components/ui/calendar.test.ts` (stable identities, locale preservation).

## Guardrails on this box

- This is a **native Linux Hermes box, no Docker**; dev projects live under `/home/john/projects/`.
- The deployed server lives outside this repo at `~/projects/saveatrip.workspace/srv/` (`saveatrip.service`, port 3040). Dependency verification must never write `srv/`.
- Product and architecture context (schema model, component boundaries, mock mode, ports) is in `references/product-and-architecture.md`.
