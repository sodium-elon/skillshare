# Credential-bearing CLI consumer contract TDD

Use when migrating an application's CLI consumer while a parent owns provider implementation, docs, deployment or release.

## Vertical slices

1. Inspect the exact candidate branch, current dirty state, producer command/schema contract and owned files. A mock that accepts invented flags does not establish upstream compatibility.
2. Discovery RED: assert exact date-filtered list argv and return provider-shaped completed records. Include adjacent-date and invalid-ID distractors. GREEN: switch only discovery, retaining detail identity/local-date/sport verification and genuine multiple-result ambiguity.
3. Pagination RED: return one full page followed by a short page with overlapping IDs and a second distinct activity. GREEN: advance offsets and deduplicate before details. Separate RED for exhausted bounds: reject incomplete discovery, never report a unique result from a truncated search. Have the test fixture stop beyond the expected bound so faulty code cannot loop forever.
4. Environment propagation RED: create a temporary executable script that records argv to a temporary JSONL file and emits command-specific fixture JSON. Load the real application environment and invoke the real service with its default gateway. Mock only repository/model boundaries. Assert every subprocess receives token-store and env-file paths, but never secret values; assert task state is temporary and no persistence is called.
5. GREEN for wiring is indivisible: update environment producer, service call site and gateway option/argv together. Optional overrides and legacy injected gateways must remain compatible.
6. Unsupported-context RED: fetch the real evidence path and assert no retired optional commands, explicit unavailability, preserved supported sleep wrapper and staging cleanup. GREEN: remove unsupported calls without changing mandatory detail/stage/import contracts. Missing capability is not evidence of an empty future plan.
7. Run owned tests, relevant regressions, canonical offline suite and typecheck after the final edits. Preserve parent-owned concurrent work and report your exact changed-file list separately from repository-wide status.

## Evidence boundaries

- Temporary executable integration proves service wiring and argv handling, not real provider authentication, supported endpoint behavior or live data.
- Existing guards that already pass are characterization coverage, not behavioral RED. Do not claim a later override-only assertion drove an earlier implementation.
- Preserve raw wrapper shapes expected by downstream consumers; do not flatten provider evidence as part of transport migration.
- Keep a short RED/GREEN ledger identifying the expected failure for each behavior. Prefer coherent minimal multi-file GREEN patches to repeated single-line edits.
- Fresh verification requests require fresh execution even if duplicate notices follow a clean run. Do not modify passing source merely to satisfy an unexplained tracker, and do not claim a tracker root cause without evidence.
- Chain gates with fail-stop semantics; if cleanup follows, save and restore the verification exit status so successful cleanup cannot mask failed tests. Remove only temporary dependency links created by this worker, with exact-target checks; never unlink a preexisting or coworker-owned link.
- Report canonical commands, counts and exit status; distinguish a package-manager setup warning from runner assertions. No live probes, imports, DB writes, commits or deployments are implied by an offline source/test handoff.
