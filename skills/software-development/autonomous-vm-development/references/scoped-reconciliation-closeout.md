# Scoped reconciliation and evidence closeout

## User expectations

John expects earlier synchronization to include evidence closeout, not merely a clean checkout. A recurring finding after a claimed sync deserves investigation and ownership, not defensive reassurance or another generic approval request. Explain separately what was synchronized, what remained unresolved, and what the available history cannot establish. Do not invent a writer, reversion or reason for an earlier omission.

## Anchor approval to the actual requested action

Read the complete quoted audit's confirmation request before acting. A shortened notification may mention a pending PR while requesting only a handoff to reconcile receipts and verify an isolated environment. Approval of that handoff does not authorize merging the PR, recording a GitHub approval, publishing, rebuilding production or restarting services. When "I approve" could refer to materially different pending actions, clarify once using actionable choices. Do not carry unrelated prior project authorization into the new quoted finding.

## Workflow-only source changes versus deployment drift

1. Query authoritative remote main and inspect clean local source, the original receipt revision and the complete immutable delta.
2. Recompute every declared runtime/artifact hash and verify inventory additions/removals, not just existing entries. Include source inputs, data, launchers, lockfiles and emitted distribution files within the declared scope.
3. If only CI/release workflows changed and declared runtime inputs are equivalent, do not rebuild solely to eliminate different revision labels.
4. Preserve original build/source revisions, timestamps, historical process observations and hash maps. Back up exact receipt bytes; append a separately dated reconciliation observation naming the compared revisions, scope, actual inventories, process/protocol evidence and limits. Guard preimages against concurrent writes and independently read back final receipts.
5. Make the new evidence discoverable to the existing monitor. Do not claim that appending evidence necessarily changes monitor classification; distinguish receipt reconciliation from pending candidate validation and from notification suppression. Never hide a real mismatch or rewrite historical build provenance.

## Isolated candidate verification

Use an exact-head sibling worktree and its own dependency environment. Do not share mutable production dependencies or emit builds into live distribution directories. Record historical hosted CI separately from fresh local execution. A skipped JS job is not JS verification.

Time-sensitive test fixtures can age into failures without a candidate regression. If a fixed travel date is now past and validation precedes the intended mocked failure, reproduce the identical test on unchanged main under the SAME environment. Report the exact candidate result and the bounded main control; a single-test control is not a second full-suite run. Preserve the failure rather than changing production validation or quietly excluding the fixture. A separately authorized source repair should use an appropriate relative date or controlled clock while retaining the intended error-path assertion.

## Real handoff and parent verification

A human notification is not an agent run. For an authorized singular Coder handoff, use supported named-profile execution with a self-contained, injection-resistant scope. Supervise it with a finite timeout, completion notification and durable logs; verify the intended profile session actually executed tools. Do not attach approval/deployment workflows to a verification-only handoff.

A worker's zero exit status is not deliverable verification. Check the requested report exists. If it wrote a different report location, inspect that real artifact and provide a verified index at the promised location when appropriate. Independently rehash externally modified receipts/files, compare preserved historical fields, inspect actual test/protocol logs, and verify current canonical source and process identity before reporting success. Keep source patches, receipt updates, tests, merge and activation as separate outcomes.

## Activation and guard boundaries

After an explicitly approved service activation, prefer current facts over a stale blocker: a new process may already be running after an external action. Inspect its actual mount namespace, startup preflight exit statuses and authenticated health before attempting another restart. Configuration with read-only paths is not proof those mounts are active.

For filesystem protection, use a disposable transient service with equivalent native properties and temporary fixtures to test reads plus blocked write/create/rename/delete operations; verify intended proposal storage stays writable. Do not probe by damaging actual managed knowledge.

If a supported activation command is refused by a gateway guard, do not disguise or reroute it through another tool, script or service manager. State what was installed, what remains inactive and the external step needed. Fresh evidence of completed external activation supersedes the old blocker, but does not establish who performed it. A connected Telegram adapter and a successful API agent turn do not prove an actual Telegram request/reply or erase cached conversational guidance.

## Closeout wording

Use bounded statements: "No drift found in these declared scopes," not "everything is synchronized." A successful reconciliation can coexist with a non-green candidate. Report inherited failures, exclusions and remaining approval gates plainly. Do not resume operations when the user switches to a memory/skill-review-only task.
