# Alexa integration update: scoped activation and verification

Use when music commands reach Alexa but selection or state reporting remains wrong, and an evidence-backed downstream integration update is being considered. Updating an old release is not itself proof of a selection fix.

## Permission and evidence boundaries

Ask separately within one approval decision for integration/dependency installation, necessary HA restart, and who initiates physical playback tests. Preserve the user's selection. An integration-only update excludes HA Core/OS updates, account changes, unrelated Hermes gateways and source merges. An approval for user-initiated playback excludes automatic speaker tests.

Before proposing an update, inspect the actual installed component manifest and command handler, recent HA logs, and the original DJ receipt. Trace command forwarding all the way to the live handler rather than relying on a downloaded development branch. A manifest requirement reports the intended dependency, not necessarily the currently loaded one. An HTTP/2 stream error is a telemetry lead, not proof of wrong-playlist causality.

## Reusable installation sequence

1. Discover the installed component and update mechanism. Inspect update entities; do not assume HACS is managing it.
2. Back up the entire installed component, preserving a local recovery artifact and a remote rollback copy. Never print account configuration, cookies or tokens.
3. Download both its exact old official release and the target official release. Use the repository release API and versioned release asset, not a mutable development snapshot.
4. Compare installed files against the old release. Review every local modification and check whether the new release already includes an equivalent safeguard. Do not lose valid installed-only fixes.
5. Validate archive member paths and link handling before extraction. Check target manifest dependencies, published compatibility and Python syntax. Local parsing is a limited preflight, not a substitute for HA runtime validation.
6. Stage the complete target component beside its destination; verify manifest and expected files before replacement. Keep remote rollback copies outside `/config/custom_components`, for example under `/config/.repair-backups/`. Avoid leaving renamed backups in the integration discovery root.
7. Run `ha core check`, then the authorized `ha core restart`. Preserve exit statuses. Do not upgrade HA Core just because an update is available.
8. Re-read all installed release files and compare SHA-256 hashes against the downloaded asset. Verify fresh HA startup logs and target Echo state. Distinguish stale log entries from the new boot.
9. Save an activation receipt with versions, hash checks, backup locations, permission scope, restart/recovery outcome and physical-test status. Correct older source-only statements in the shared task handoff.
10. If the user owns testing, report readiness and wait for the fresh listening report. Available/idle state or cleared stale artwork is not correct-playlist proof.

## Dependency-transition recovery

A package replacement can mix old imported modules with newly written dependency files during startup. The general recovery pattern is: capture the exact fresh error, restore a verified baseline if service is unavailable, confirm entity recovery, consult the matching upstream issue, and make only a bounded justified retry under existing authorization. Do not turn a transient resolved import error into a permanent environment restriction or recommend arbitrary package downgrades.

An upstream example is Alexa Media Player issue [3617](https://github.com/alandtse/alexa_media_player/issues/3617): conflicting aiofiles requirements could leave one process using modules from different versions during startup. Its discussion describes an upstream AlexaPy dependency-pin correction. Read current manifests and issue resolution before applying any workaround; version pins in historical discussion are not current install instructions.

## Illustrative evidence, not a standing version policy

In the December 2026 investigation, the installed component was 5.16.0 and the chosen official target was 5.24.1 (manifest: AlexaPy 1.40.0). Comparison against the old release identified one local binary-sensor safeguard; the target implemented equivalent safe attribute handling. After initial startup trouble, verified rollback and reapplication restored integration availability. All 51 release files matched the official asset, the Echo returned idle with fresh metadata, and the stale SR P3 snapshot cleared. No music was dispatched by the operator. Correct named-playlist selection remained pending the user's physical test.

Those observations establish activation/recovery only. Do not cite this update as a demonstrated cure for default Apple Music playback, reuse those versions without discovery, or treat a cleared stale snapshot as repaired Amazon name resolution.
