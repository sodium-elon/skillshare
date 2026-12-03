# Native plugin drift: readiness, receipts and installed-only ownership

## Reusable repair sequence

1. Verify the requested release base against the live remote. Create the explicitly named sibling worktree/branch from that SHA; leave conflicted worktrees, their indexes/rebase metadata and installed profiles untouched when source-only work is requested. Read installed source as evidence, not as automatic authority.
2. Classify installed deltas before adopting them. Preserve useful behavior, not necessarily the exact implementation. A blanket exemption for every tool outside a small execution list can unintentionally exempt browser JavaScript and process stdin. Prefer an explicit inert editing-tool allowlist and retain actual execution-surface bypass tests.
3. Exercise the complete real host path with mocked transport: successful full skill load in turn A → dispatch pre-hook in turn B → registered handler → post-hook result observer → matching lifecycle directive in turn B. Do not execute lifecycle writes or playback transport to prove a directive permits them.
4. Separate session readiness from operation authorization and receipt scope. If readiness is session-scoped, both pre-hook and post-hook must consult that state. Do not leave the observer requiring membership in the skill-load turn. Retain valid host context checks, profile checks, positive supported-result validation, command/target agreement and request-key correlation. Session readiness does not authorize historical playback.
5. Write and run each behavioral RED before its minimal GREEN. Keep previously passing guards as characterization coverage rather than claiming they demonstrated a defect. A missing adapter file can establish a source-ownership/scaffolding RED, but is not a behavioral resolver regression.
6. Test current receipt acceptance plus wrong session/turn/request rejection, failed-retry invalidation, missing context, revoked/unready sessions and malformed/contradictory results. Omitted request keys may allow dispatch while still refusing lifecycle correlation if that is the established contract.
7. Verify in the exact candidate worktree using the requested interpreter and project linter. Record full-suite results and skip reasons; host integration tests must actually run when the host is available. Enumerate BOTH tracked changes and untracked candidate files when producing hashes. Do not stage merely to make a diff/stat include new files.

## Resolver adapter isolation

When versioning an installed adapter to a separately owned resolver, preserve its established CLI/API semantics and document host import-path assumptions. Do not call the real resolver just because the adapter describes it as read-only.

Execute the repository adapter through `runpy.run_path` with synthetic parent and child modules (`voice_stack` and `voice_stack.music` in this example) installed in `sys.modules`. Stub only the external resolver; run the adapter's real argument handling and JSON output. Redirect profile home, forbid socket creation/subprocess dispatch, and restore `sys.path` and module state. Test Unicode command output, clarification passthrough, missing-argument exit, import-only behavior and exception propagation. Import-only safety refers to not calling the resolver function; dependency imports themselves can have effects. Do not overclaim that blocking Python sockets proves every possible C-backed database path is isolated—the synthetic dependency substitution is the essential boundary.

## Three ownership classes

- **Actively referenced adapter code:** candidate for reviewed canonical source with isolation tests.
- **Personal mutable recognition vocabulary:** profile-owned runtime data, not public fixtures or taste evidence. Ignore the exact source path, preserve installed copies during later deployment, never mirror-delete or publish entries.
- **Superseded mutation/logging helper:** retired/quarantined, not revived to eliminate a drift warning. Parent/operator owns any explicitly authorized private archive outside active discovery roots. Document retirement without moving installed files in a source-only task.

## Verification notices and closeout

If a new message explicitly requests a fresh test run, execute it now—even if the notice repeats and prior tests passed. Do not answer with copied earlier results while implying they are newly executed. Read the new output, report the actual count/exit status and keep verification authorization separate from commit/install/restart authority. An unexplained tracker notice is not proof of a code regression or justification to modify passing code.

Example evidence from the music-preferences reconciliation: the final offline suite ran with the PostgreSQL test DSN unset and returned 145 passed, 7 explicitly skipped DB integrations; real-host hook tests used mocked transport. These are historical results, not a baseline or count to promise in future work. Fresh installed plugin/skill/adapter hashes matched the prior audit, while all changed source/test/docs files—including untracked additions—received a candidate SHA-256 manifest.
