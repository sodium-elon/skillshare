# Experiments dependency-maintenance details

Distilled from the repo-owned `docs/dependency-maintenance.md`. When these
details drift from the repo file, the repo file wins.

## Canonical verification path

Use the existing pnpm lockfile and an isolated sibling worktree. Do not load
wrapper environment profiles, run deployment commands, or write to shared
`srv/`. For isolated Astro verification set `SRV_DIR` to the candidate's own
`dist/`; the config otherwise defaults to the shared runtime path.

Run the actual check pipeline (Node tests, `astro check`, and `biome lint .`)
and an isolated `astro build`, plus strict-peer resolution and a frozen
script-suppressed install.

## Compatibility decisions

The November 22, 2026 refresh keeps TypeScript 6.0.3: current
`@astrojs/check@0.9.12` supports `^5.0.0 || ^6.0.0`, not TypeScript 7.0.2.
Re-query the checker's current registry peer range every maintenance run, and
upgrade to the highest supported stable compiler once the range widens. This
is not a permanent exclusion.

Preserve existing release-age exclusions and build permissions; reject
automatic new exemptions. On Biome changes run `biome migrate --write`, inspect
its exact policy diff, then retry the complete pipeline.

Keep dependency maintenance patch versions in the app manifest. Source landing
never authorizes production activation.
