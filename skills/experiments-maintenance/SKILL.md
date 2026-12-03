---
name: experiments-maintenance
description: Maintain the experiments repo (sodium-elon/experiments, Astro) per its repository-owned rules — dependency updates, isolated verification gates, the SemVer-on-every-merge hard rule, and running-release provenance (the service must be built from released main). Use for any work in that repo, especially dependency upgrades, repair patches, and verification runs.
---

# Experimental Maintenance

Applies to work in `/home/john/projects/experiments.workspace/experiments` (GitHub `sodium-elon/experiments`, Astro + pnpm + Biome). The repo owns durable guidance in `AGENTS.md` and `docs/dependency-maintenance.md`; this skill is the distilled operational version. **If this skill and the repo files conflict, the repo files win — update this skill to match.**

## Hard rule: SemVer on every merge to main

- Do not merge into `main` unless the same PR bumps `version` in the applicable app/release `package.json`. Patch = fixes and maintenance (including docs, tests, CI, internal changes); minor = backward-compatible features; major = breaking changes.
- Use the latest remote `main` as the baseline; recalculate if it advances. Keep affected lockfile metadata in sync; do not bump unrelated packages or runtime copies. No applicable manifest = no bump needed.
- If a separate release PR or post-merge workflow conflicts, stop the merge and reconcile with John. Don't bypass checks or bump twice. A bump authorizes no tagging, publishing, or deployment.
- Full workspace policy: `/home/john/projects/STRUCTURE.md`.

## Maintenance scope & authority

- Work in an isolated sibling worktree using the existing pnpm lockfile. Do **not** load wrapper environment profiles, run deployment commands, or write to shared `srv/`.
- For isolated Astro verification set `SRV_DIR` to the candidate's own `dist/`; the config otherwise defaults to the shared runtime path.
- John authorizes *tested* dependency maintenance and narrow compatibility repairs without a PR. Source landing never authorizes production activation; deployment/restart requires separate authorization.

## Dependency guidance (see `references/dependency-maintenance.md`)

- Keep TypeScript 6.0.3: current `@astrojs/check@0.9.12` supports `^5.0.0 || ^6.0.0`, **not** TypeScript 7.0.2. Re-query the checker's current registry peer range every maintenance run and upgrade to the highest supported stable compiler once the range widens. This is not a permanent exclusion.
- Preserve existing release-age exclusions and build permissions; reject automatic new exemptions.
- On Biome changes run `biome migrate --write`, inspect its exact policy diff, then retry the complete pipeline.
- Keep dependency maintenance patch versions in the app manifest.

## Required verification

Run the actual check pipeline and an isolated build, plus strict-peer resolution and a frozen script-suppressed install:

```sh
pnpm check   # node --test test/**/*.test.ts + astro check + biome lint .
pnpm build   # isolated astro build (SRV_DIR pointed at the candidate's dist/)
```

Never use dev hooks, real dotenv files, wrapper env profiles, or shared `srv/` as a verification shortcut.

## Running release provenance

- The deployed service is `experiments.service` (port 5000), `WorkingDirectory=/home/john/projects/experiments.workspace/experiments`, `EnvironmentFile=.../env-profiles/prod.env`, executing `node /home/john/projects/experiments.workspace/srv/server/entry.mjs` (Astro build output under `srv/`).
- The running version must be built from the released revision of authoritative remote `main` — never from dirty source or local-only commits — with provenance verified.
- Deployment (build/install/restart) requires **separate John authorization**. This skill never deploys; source merges leave the runtime intentionally pending until that authorization exists.
- The read-only `daily-project-production-convergence` cron (09:00) verifies main state, artifact provenance, and SemVer version vectors. A healthy audit is verification, not deployment permission.

## Skill sync

This skill is installed into skillshare from `github.com/sodium-elon/experiments/skills/experiments-maintenance` (commit-pinned). After repo changes, refresh with `skillshare install -u github.com/sodium-elon/experiments/skills/experiments-maintenance` (or `skillshare update`) so every synced target tracks main.
