# Canonical Git–service convergence

Use when source checkouts, remote main and deployed services/artifacts may have drifted. Covers web apps, MCP servers, installed plugins/skills, launchers and timer-driven jobs.

## Production contract

John requires settled implementations in verified remote main BEFORE production rebuild/install/restart. An open PR, local commit, staged patch, green test or installed working copy is not a release. Preserve human merge approval and scoped restart authorization. Development ports/artifacts and explicitly authorized temporary production trials are exceptions, not settled releases.

## Read-only inventory first

Capture four identities before changing anything:

1. Git: all remotes, intended release remote, branch, HEAD, local main, cached remote-main ref, status, stashes and divergence.
2. Workspace/artifacts: process cwd, source paths/hashes, deployed files, release manifests and timestamps.
3. Service: loaded unit, drop-ins, ExecStart, PID/executable, active/enabled state and start timestamp. Include gateways and timer services; cwd need not be the source repository.
4. Remote automation: directly verified main SHA, PR state, commits a push would include and workflows that can advance main afterward.

For cross-project audits, distinguish primary repositories from sibling feature worktrees. Find actual consumers from services/processes rather than assuming every project is deployed. Exclude secrets, caches, backups, vendor binaries and runtime data from source drift assertions.

```bash
git -C "$repo" remote -v
git -C "$repo" branch --show-current
git -C "$repo" rev-parse HEAD main
git -C "$repo" status --short
git -C "$repo" ls-remote "$release_remote" refs/heads/main
systemctl --user show "$unit" --property=MainPID,FragmentPath,DropInPaths,WorkingDirectory,ExecStart,ActiveEnterTimestamp
```

Do not assume cached `origin/main` is fresh or origin is the release authority. A fork can own production main while origin names upstream. Determine authority from project guidance/release evidence. A remotely verified SHA may not exist locally: failed `git show` is not proof a file is absent. Obtain the blob through an authorized fetch or read-only remote API before comparing.

## Evidence classes

- **Checkout drift:** dirty, behind release main or on another branch. Does not prove a separate `srv/` deployment contains those changes.
- **Installed-file drift:** installed plugin/skill/launcher differs from release main or is absent there. Does not prove which bytes an already-running process loaded.
- **Deployed-artifact drift:** build metadata/hash evidence maps production artifacts to another revision or uncommitted content.
- **Unknown provenance:** insufficient revision/hash evidence. Do not certify convergence from a clean repo, active PID or timestamps alone.

Compare installed files against release-main blobs, the primary worktree and relevant sibling worktrees. Use byte equality and SHA256; explicitly handle missing blobs and exclude backups/caches. Installed-only files or files matching no inspected worktree require recovery/review before reinstalling. A deployed tree can mix independently copied versions.

```bash
git -C "$repo" show "$verified_main_sha:$relative_path"
sha256sum "$source_file" "$installed_file"
```

A recorded server-entry hash matching the current entry proves continuity for THAT file, not the entire build. Prefer a deployment SHA plus a manifest of relevant artifacts. Installed bytes, loaded runtime bytes and physical device behavior are separate evidence levels.

A staged/unstaged mirror image can be a mangled index. Compare suspicious worktree files to HEAD; if equal, normalize only the index within authorized scope. Otherwise preserve and identify real changes before checkout/reset. Never stash/reset/delete blindly or preserve a dirty tree as a vague fallback.

## Promotion and deployment

1. Recover the intended settled implementation without sweeping unfinished work into a release. Audit every commit a push would include.
2. Run project verification with development/scratch output that cannot overwrite production. Inspect scripts FIRST: writing directly into live `srv/` is already a deployment side effect.
3. Publish a scoped PR or explicitly authorized direct-main change. Audit permission does not authorize merge/deploy; retain human approval gates.
4. After merge/push, independently verify remote main and synchronize the clean canonical main checkout. Only then run the documented production build/install command.
5. Version units, launchers, installers, coordinators and tests with source. Keep secrets/env/runtime data outside Git. Remove obsolete operational copies only after replacements are live and cleanup is authorized.
6. Gate live build/install paths against dirty, non-main or unpublished source BEFORE overwriting production. A restart-only guard is too late. Cached remote-ref equality is not freshness proof; record remote verification at release time and artifact provenance without unnecessarily requiring network access on every ordinary boot.
7. Restart only the authorized service/profile after successful build/install. Verify deployed manifest, cwd/unit source and a scoped functional operation. Read installed skills/plugins back after restart when shutdown hooks may edit them.

A guarded launcher with read-only preflight can be exercised without starting a server. Branch/status/HEAD checks plus build-file existence do not certify that the artifact was built from that SHA.

## Session watchdog contract

Separate transport readiness from expired authentication:

- readiness failure → short bounded poll, no credential submission;
- authenticated success → silent exit 0;
- explicit invalid session → lock, recheck, one bounded login/restart, verify;
- repeated failure → precise alert, no retry loop.

Test healthy, startup-delay, recovery and failed-login paths with deterministic mocks. Verification must not replay historical requests or cause unapproved playback/data mutations.

## Release workflow trap

A successful workflow may push a release/version-bump commit after its initiating commit. Wait for the complete workflow, verify main again, synchronize to the final SHA, rebuild/restart within authorization and repeat artifact/runtime verification.

## Closeout

- Relevant source clean and synchronized with intended remote main.
- Installed files/artifacts mapped to that release with adequate hash/manifest evidence.
- Exact service/profile verified; physical behavior claimed only if exercised.
- No stale active operational references; unrelated feature branches/stashes preserved unless cleanup is authorized.
- CI/release and real timer behavior checked when in scope.
- Audit findings distinguished from completed reconciliation. Pending delegated evidence is not completed work. Do not duplicate substantial delegated probes just to fill the wait; verify returned hashes/handles before incorporating claims.

Keep reports outside canonical source trees unless intentionally versioned. Guidance changes are not executable deployment guards; an audit is not a repaired release.
