# Authorized release closeout

## Trigger and user expectation

Use when John explicitly requests the clean working local version to be on GitHub main, committed, pushed, deployed and the relevant gateway restarted. Treat all named steps as delivery requirements. Do not stop at review approval or describe remaining authorized steps as optional. If permission is absent, explain the exact boundary briefly rather than appending a blanket list of actions not performed.

## Minimal execution sequence

1. Inspect instructions, Git status/index/untracked files, branch/remotes, ahead-of-main commits, package scripts, installed service units and launchers. Establish which services and profile are actually affected. Confirm the intended Git identity without changing global authentication unnecessarily.
2. Classify the dirty tree before staging. Include tested reusable code, tests, installers and canonical knowledge. Do not ship generated Python caches or activity-specific mutation scripts merely to obtain clean status. Preserve uncertain scratch outside the repository; do not execute it or erase other workers' changes.
3. Freeze the patch and compare asynchronous reviewer hashes with current bytes. An old finding may already be fixed; reproduce it against current source. A passing verdict covers its reviewed scope, not arbitrary newly staged code.
4. Inspect the staged diff, including formerly untracked files. `git diff --check` alone misses whitespace problems in untracked files; run `git diff --cached --check` too. Scan added content for credentials and unsafe execution. Run canonical tests/typecheck plus affected integration tests AFTER the last edit—even a trailing-blank-line cleanup. Green results before that edit are not fresh final evidence.
5. Commit the authorized scope, promote to main without rewriting unrelated history, push normally, and compare local HEAD with a fresh remote-main lookup. Prove zero dirty files; a successful push message alone is insufficient.
6. Build from the final main checkout using the established production script. Inspect build configuration and output paths first: the script may already emit into wrapper `srv/.output`; do not assume the repo's `.output` needs copying, delete a live build, or introduce deployment scaffolding gratuitously.
7. Install/verify the canonical skills if part of the release. Restart only authorized app/profile services through the discovered supported commands. The CLI reading current source, deployed web server and loaded gateway skill snapshot are distinct layers.
8. Reverify skill bytes after gateway restart. Graceful shutdown/self-improvement hooks can edit profile snapshots after a pre-restart verification. Preserve/inspect any drift before replacing locally edited knowledge.
9. Check the app's direct HTTP endpoint and actual reverse-proxy host, then exercise its meaningful read-only consumer. Check gateway runtime state and configured platform connection states; an active systemd process alone does not establish messaging readiness. Avoid unsolicited messages or speaker tests.
10. Recheck Git cleanliness and local/remote equality. Save non-secret release evidence outside the source checkout when useful, then report exact completed layers and any remaining blocker.

## Verification examples for the AlphaRunner/Sportscoach class

Discover paths and service names anew rather than copying these as universal defaults:

- `pnpm run test --run`: direct canonical Vitest evidence, with flags forwarded correctly.
- `pnpm exec tsc --noEmit --pretty false`: typecheck.
- `python -B -m unittest scripts/test_install_sportscoach_skills.py`: installer behavior without generating bytecode debris.
- `pnpm run test:coach:postgres`: temporary PostgreSQL fixture checks for rollback, preservation/provenance, idempotence and stale-scope rejection; not production-row mutation.
- `pnpm run build:prod`: inspect the actual destination and configured production environment; keep secrets outside Git.
- `python -B scripts/install-sportscoach-skills.py --install` followed by `--verify`: canonical snapshot materialization, only for the authorized profile.
- `hermes --profile sportscoach gateway restart`: supported profile-scoped restart, after checking live help/docs.

A read-only run-analysis replay should pin date/activity, snapshot the stored summary before and after, require a real nonempty brief, assert unchanged canonical data, and measure actual elapsed time. Preserve the latest result without claiming a latency guarantee.

## Final proof matrix

- Local branch: main; working tree/index clean.
- Git: local HEAD equals fetched or directly queried remote main; account/author correct.
- App: final-main production build, restarted target runtime, meaningful HTTP/consumer probe.
- Skills: installed canonical content byte-verified after restart.
- Gateway: restarted intended profile, running runtime, configured platforms connected.
- Safety: unrelated gateways untouched; no real datastore mutations for tests; scratch and secrets not committed.

If an evidence tracker requests fresh verification after an edit, run the canonical command directly, then the specific changed integration script. Do not argue from an earlier build or chain a network failure in front of the deterministic test gate. Report the actual exit/results and unchanged clean state.
