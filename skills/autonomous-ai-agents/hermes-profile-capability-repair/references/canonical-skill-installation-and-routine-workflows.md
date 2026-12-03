# Canonical skill installation and routine CLI ownership

## Installation failure class

A profile can discover repo skills through `skills.external_dirs` while direct file reads still fail: local `SKILL.md` entrypoints were renamed to inert backups to prevent duplicate discovery, canonical instructions still reference those missing paths, and references exist only under the profile.

Investigate both discovery and direct paths. Inspect source files, symlinks, installed backups, external directory configuration, and the actual discovery implementation. Do not infer installation health from a single successful `skill_view`.

Repair pattern:
- Version canonical SKILL.md, references, and any compatibility scripts in the authorized repo.
- Preserve original reference bytes before replacing installed files. Exclude generated caches.
- Materialize byte-verified snapshots inside the profile's skill root. File symlinks to external repo references fail Hermes `skill_view`'s path-safety check even when discovery and direct `read_file` succeed. Do not weaken that check. Keep a manifest of installed hashes so canonical updates replace unmodified managed snapshots but refuse locally edited knowledge. Preserve inert backups and unmanaged files.
- Remove the matching canonical repo directory from the profile's `skills.external_dirs` through supported config editing once complete local snapshots exist; otherwise `skill_view` rejects duplicate bare names as ambiguous. Preserve other external directories.
- Preflight all replacements; refuse divergent installed knowledge before changing any file.
- Add a small idempotent installer/verifier, tested in temporary source/profile trees. Require legacy knowledge when entrypoints promise it.
- Check real target-profile discovery and call `skill_view` for every linked reference/script, not merely the entrypoint. In the examined Hermes version, external links can deduplicate by resolved identity, while materialized local/external copies collide. A single row in `skills list` is not proof that bare-name `skill_view` works. Require unique successful bare-name loading and successful supporting-file reads.

Worked AlphaRunner paths:
- Repo: `/home/john/projects/alpharunner.workspace/alpharunner`
- Canonical: `skills/{sportscoach-decisions,running-coaching,alpharunner-garmin-run-import}/`
- Installer: `scripts/install-sportscoach-skills.py --install` / `--verify`
- Installer regressions: `python -B -m unittest scripts/test_install_sportscoach_skills.py`
- Authorized installed view: `/home/john/.hermes/profiles/sportscoach/skills/`

## Routine workflow contract

The main domain agent owns routine CLI execution, evidence review and final communication. Generic delegation is not the default import engine. Preserve exact original request text, date/shoe provenance and real event ID; resolve relative dates against the request timestamp/timezone, not a later retry. A recommendation or classifier choice is not proof of use or authorization.

Pin immutable scope in durable state, read it back, persist real approval before slow analysis if approval expires, execute the tested handler, verify actual persistence, then deliver a final reply. After interruption, inspect the durable task before retrying; running/failed writes may require reconciliation. Do not invent event IDs or silently refresh expired approval. No code edits, scratch programs, tests or builds merely to log a routine activity.

## Safe subprocess diagnostics and authenticating read-only probes

`execFile` errors may embed argv, private stdout/stderr and credentials in `message` or `cause`. Build a fresh error using only bounded numeric exit status, allowlisted OS error codes/signals, and boolean killed metadata. Do not attach the original error or expose profile payloads, env values, token stores or passwords. An ENOENT/EACCES/timeout is not an authentication diagnosis.

Use vertical tests: exit status RED→GREEN, a real missing executable RED→GREEN, then signal/killed RED→GREEN. Probe the actual read-only application path using current environment resolution, not merely the CLI independently. Report success/failure metadata only. If the alleged failure no longer reproduces, report that; do not change defaults or log in speculatively.

## Live relay and owner verification

An explicit specialist prefix should route before semantic inference; verify original text preservation and the real profile/session endpoint. An existing turn in the specialist's own session proves forwarding happened, but not that its later generic delegation was safe or that domain persistence completed.

Regression coverage should include: explicit prefix without a classifier credential, quoted/non-leading prefix not treated as a destination, unchanged date/item text at the owner boundary, failed API without contextless fallback, empty completion without a success claim, and exactly one delayed failure delivery after an acknowledgment. Convert owner failures into explicit deliverable text before the slow future completes; otherwise a callback that discards exceptions can leave the user with only an acknowledgment. Preserve unrelated specialist behavior.

For live verification, create a fresh, uniquely titled read-only session through the specialist's actual API. Explicitly prohibit imports/task operations, database writes, login/recovery, delegation and audio calls. Ask it to load the repaired entrypoints and their legacy/supporting references and run one status-only authentication/capability probe. Observe tool lifecycle events, then inspect actual success results and the executed command in the canonical session store. Separately probe the real application wrapper with configured environment resolution when that wrapper was the alleged failing boundary. Do not replace wrapper proof with a standalone binary check.

If installed and workspace plugins differ because unrelated unfinished work exists, apply only scoped repair hunks. Test the actual installed module as well as source, compare the repaired functions, activate only authorized services, and verify dependent connections. No unsolicited speaker tests or duplicate domain writes. Physical delivery remains unproven until the user's real observation.

## Fresh verification evidence

Inspect each repository's scripts and use its canonical runner directly, with an explicit working directory. For Vitest's watch-mode `pnpm run test`, use `pnpm run test --run`. Mixed-language repairs need separate coverage: a passing TypeScript suite does not exercise a Python installer, and a passing voice-plugin suite does not prove the installer safe. Python unittest fixtures can also be exercised with `python -m pytest scripts/test_install_sportscoach_skills.py`; use the established interpreter, not a newly invented environment.

On a repeated unverified notice, honor the requested relevant runner once against the current files and report assertion counts and exit status. Do not infer a code failure or invent a tracker root cause when real execution is green. Reconcile flagged temporary files: if a one-use config editor has already been deleted, report its absence rather than recreating it merely to satisfy a stale path list. Verification-only steering does not authorize commits, deployment, restarts or unrelated refactoring.

Combine canonical tests with installer verification, type checking and appropriate requested builds/diff checks. Distinguish passed assertions and exit code from existing runner warnings; never describe noisy output as pristine. Keep source tests, installed-artifact tests, live capability probes and physical user verification as separate evidence.