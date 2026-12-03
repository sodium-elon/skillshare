# Migration evidence and scope checkpoints

## Authorize the task before resuming it

Reference-only compaction summaries, historical goals, queued plans, and prior assistant intentions are not a current executable request. Identify the latest actionable user instruction and its scope before writes, installs, commits, pushes, or resumed work. If no actionable request follows a reference-only summary, do not resume historical work. For a request to summarize or update skills, stay within that request rather than completing the underlying engineering task.

If unrelated work was accidentally started, stop further mutations, disclose verified side effects and unfinished files, and distinguish observed state from assumptions. Do not perform an unrequested remote rollback to hide or compound the error.

## Diagnose published API migrations at the consumer boundary

1. Inspect the installed package's actual version, exports, files, types, and implementation; consult authoritative release/migration documentation. An import spelling that worked in the prior package is not proof that it resolves in the new release.
2. Establish a narrow behavioral or typechecking failure against the real consuming path. A test failing because its implementation file does not exist is scaffolding RED, not evidence of the behavior under repair. Do not intentionally introduce broken production code merely to manufacture an additional RED transcript.
3. Make the smallest supported migration. Prefer public client APIs over removed runtime hooks, private internals, unsafe casts, or arbitrary version reversions. For broad import-path changes, verify every rewritten published target and inspect the resulting diff.
4. Preserve semantics that compilation cannot establish. Replacing a narrow store subscription with a global client subscription requires filtering unchanged selected state, avoiding debounce resets on unrelated events, retaining imperative reads without extra renders, and disposing listeners. Check scope/thread rebinding as well as ordinary updates.
5. For newly asynchronous APIs, inspect all affected callers, not just compiler errors. Await completion before reporting IPC success; propagate failures; handle fire-and-forget callback rejections. Test completion ordering with a deferred promise and test rejection propagation without logging payload contents.
6. For tokenizers and renderers, inspect discriminated unions and new host callbacks. Handle nonprinting control tokens explicitly and propagate readonly contracts through genuinely read-only consumers rather than casting away the contract or copying in a hot path without need. Use the published renderer's terminal-specific behavior as evidence, not as permission to add unrelated features.

Examples worth rechecking against the selected release: a package may move component entry files under exported directory indexes; a tokenizer may add OSC control tokens; a React reconciler may require a new host callback; an Electron clipboard API may replace synchronous image helpers with asynchronous ClipboardItem operations. These are diagnostic examples, not permanent package/version rules.

## Bind verification to the final artifact

- Determine whether consumers load workspace source or built dist output. After changing source, run the canonical build/check sequence that refreshes locally consumed artifacts before interpreting repeated runtime errors. A standalone test against stale dist does not invalidate the new source fix or verify it.
- Read unhandled-error sections and the actual command exit status. A run with every assertion passing but unhandled exceptions and a nonzero exit is failed.
- Record source revision, dependency graph, command, child exit code, log path, warnings, and which build artifacts were refreshed. Re-run final gates after later source or lockfile changes.
- If a wrapper stores results as JSON and exits zero, inspect the child result. Wrapper success is not test success, and test success is not deployment success.

## Evidence-backed closeout

Maintain an incremental checkpoint while working so tool/time exhaustion does not erase the distinction between done and attempted. Report separately: implemented; focused tests passed; full required gates passed; committed; pushed; merged; primary checkout reconciled; production activated. Verify commit identity and local SHA, fresh remote SHA/ref, merge status when relevant, and primary status before claiming each Git milestone. A landing helper invocation or its outer exit code alone is insufficient.

List unfinished files explicitly, especially regression tests referring to a not-yet-created module. Preserve useful work and report exact blockers rather than claiming completion or continuing into unrelated historical tasks. When reporting an isolated candidate, make clear that it is not a completed or landed deliverable.
