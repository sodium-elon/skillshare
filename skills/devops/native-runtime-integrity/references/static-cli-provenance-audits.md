# Static CLI provenance audits

Use for read-only deployment/drift investigations where invoking even a version command or importing a client is outside scope. This is a verification method, not standing authorization to repair anything.

## Evidence sequence

1. Read the actual current report programmatically and extract only relevant findings. Treat it as a lead, not current proof. Read canonical operational/deployment receipts directly; preserve their original dates and limits.
2. Discover production authority rather than assuming `origin`. Use fresh `git ls-remote <authority> refs/heads/main` without fetching when Git writes are forbidden. Compare canonical HEAD/local main/status and installed checkout separately. Dirty instruction files in canonical source are not automatically installed executable drift.
3. Rehash every declared artifact using current bytes. Record missing/unreadable errors precisely. Follow symlink chains from consumer launcher to interpreter; distinguish a dangling convenience alias from the absolute path the application actually uses. Do not retain a missing-path diagnosis after a fresh matching read.
4. For editable Python packages inspect, without executing Python from that environment or importing the package:
   - `.python-version`, `requires-python` and lockfile;
   - `.venv/pyvenv.cfg` and Python symlink targets;
   - generated console script shebang and entrypoint;
   - installed `*.dist-info/METADATA`, `entry_points.txt`, `direct_url.json`;
   - editable `.pth` file and actual source binding;
   - resolved interpreter and launcher SHA-256.
5. Compare immutable receipt-source-commit..current-main changes. Enumerate additions as well as recorded paths. A package version bump plus unchanged implementation is different from changed application code; editable source identity does not refresh installed distribution metadata automatically.
6. Discover the documented install/update mechanism and an actual executable package-manager path. An available alternate absolute package-manager path can avoid changing another profile or global PATH. Do not persist the transient absence of an alias as a permanent environment fact. Report an authorized future locked-sync seam, not a command you claim to have run.
7. Inspect deployment helper mapping before recommending it. A helper may span multiple profiles even when only one plugin manifest differs. Clean-main checks and previous-manifest preflight do not confer cross-profile authorization. Never substitute a recursive directory-replacing installer where unmanaged local knowledge must survive.

## Two independent comparisons

Maintain these independent vectors:

- installed bytes vs actual deployment receipt: continuity, corruption or unexpected local edits;
- declared deployment and installed bytes vs current authoritative release: pending release/code/metadata differences.

A receipt consumer should also discover managed additions/removals, validate safe target paths, preserve unmanaged references, and retain separate activation/dependency/memory uncertainty. Replacing detached inventory snapshots with actual receipt consumption helps explain expected older deployments, but suppressing latest-main deltas would hide true differences.

## Minimal regression seams

Propose isolated fixture tests, without running them when writes/tests are out of scope:

- valid old receipt with a real newer release remains a release delta, not corruption and not healthy convergence;
- installed-code modification fails receipt integrity;
- metadata-only release change remains visible despite identical implementation;
- added/removed managed paths are detected beyond the old hash map;
- symlink alias failure does not invalidate a different working consumer path;
- malformed/path-escaping receipts fail closed;
- local-only knowledge survives deployment preflight and approved updates;
- static binding success never implies authenticated request or loaded-process success.

## Reporting

Return concrete source/installed/receipt file handles, fresh comparisons and narrow repair/testing seams. Explicitly state which application/import/version/auth/data actions were not performed. Historical receipts should remain historical; emit a new bounded receipt only after an authorized deployment and real verification, never by stamping current HEAD over old evidence.
