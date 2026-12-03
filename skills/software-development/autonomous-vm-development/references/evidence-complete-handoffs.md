# Evidence-complete handoffs, isolated fixtures and non-runtime reconciliation

## Publication is the deliverable

Use when an engineering task includes publishing a review PR, especially when work runs in another profile or a one-shot CLI.

- Define completion before dispatch: verified patch, independent review of frozen bytes, commit/push, actual PR URL, exact remote head, and requested reviewer read back from GitHub. Passing tests or a local branch is not a review handoff.
- Request the required machine-readable review schema on the FIRST dispatch. Include the reviewed file/diff hashes and, when relevant, staged tree. Avoid a second review cycle caused solely by discovering the publication script's schema requirement afterward.
- A zero-exit `hermes chat` can still return a final message saying a background review is pending. Its supervisor must inspect the actual report, GitHub and worktree; do not interpret process completion as task completion. The one-shot worker must retain ownership through prerequisite review/publication, or explicitly transfer the unfinished steps to a live supervisor.
- Do not start another editor while the original worker owns the candidate. Once it has stopped, the parent can resume publication after matching the independent verdict to current file/diff/tree hashes and rerunning any required final gates. Do not bypass review or hooks merely to catch up with a promised handoff.
- When John says “lmk when there is a PR,” suppress routine progress messages and intermediate success callbacks. Notify with the real URL and verified reviewer assignment, or a genuine blocker. A status question still gets a fresh, direct answer; do not label an unpublished patch ready for review.
- If the expected completion report is missing, inspect the actual run log and returned artifact paths. An alternate report may contain useful evidence, but the supervisor must verify it and create/read back the promised index rather than announcing success from exit code alone.

## Aging date fixtures: repair the test, not production validation

A test expecting a mocked transport error can fail before its mock runs when a hard-coded departure date becomes past. Its output then describes date validation rather than the intended connection-error behavior.

1. Reproduce the existing assertion failure before editing. Confirm that validation is masking the mocked operation.
2. Compare the same failing test on unchanged main in the SAME isolated environment. A matching failure is inherited evidence, not a regression caused by an unrelated dependency PR.
3. Reuse the project's clock and date conventions. For a future-date fixture, a modest relative buffer can preserve intent:

   ```python
   from datetime import datetime, timedelta
   travel_date = (datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d")
   ```

   This is an example, not a universal buffer or timezone policy. Match the production validator and supported travel window. Do not just replace one expiring literal with another.
4. Preserve the original mock, error classification, exit-code and log-path assertions. Do not weaken production validation, skip the test or add a broad clock framework for a one-test fixture defect.
5. Run targeted GREEN, the relevant offline suite and lint/format gates. Keep live-network exclusions and dependency warnings explicit.

## Network isolation with local HTTP fixtures

An offline suite may legitimately start local MCP/HTTP servers. A new network namespace without an enabled loopback interface can fail those tests even though external access was correctly removed.

Where supported, use an isolated namespace with ONLY its loopback enabled:

```bash
unshare -Urn sh -c 'ip link set lo up && exec .venv/bin/python -m pytest tests/ ...'
```

Verify the namespace's interfaces/routes, keep genuine external-service tests excluded explicitly, and retain the initial failure plus corrected run. This is test-environment setup, not permission to change application networking or disable isolation. Use the platform's supported isolation alternative when namespaces are unavailable.

## Workflow/test-only merges and truthful receipts

Do not rebuild or restart healthy production merely because a historical receipt's commit differs from current main.

- Compare immutable base/current source deltas, all declared runtime-input hashes, full emitted-file inventories, launcher/unit/interpreter fingerprints and current process/protocol evidence. Hash equality without inventory equality can miss additions/removals.
- If differences are limited to workflows/tests and declared runtime contents are unchanged, preserve the original build revision, timestamps, historical PID and gate claims. Append a separately dated source-equivalence/current-observation section. Back up exact receipt bytes, enforce preimage guards and read back every write.
- Include the scope and limits: source/distribution equivalence does not attest every installed dependency or process-memory byte. Do not stamp today's main onto an old build or silence the monitor to hide unresolved evidence.
- After the fixture repair merges, test merged main, synchronize the clean primary checkout, refresh the scoped observation and inspect current hosted checks. An unrelated candidate's old green CI is not transferable.
- Concurrent actors can merge or restart while verification runs. Recheck actual main, PR state, PID and bytes; distinguish external activity from actions performed by this task. Retire stale approval/restart blockers rather than repeating already-completed operations.
- Preserve test logs outside the candidate before retiring a clean, proven-merged worktree. Do not remove its isolated interpreter before final merged-main checks that still require it.

## Approval and activation are different evidence

A quoted housekeeping report defines the approval scope. Approval of a receipt reconciliation/candidate-verification handoff is not approval to merge, publish packages, rebuild or restart production. A later approval of a named protection/restart step must also remain scoped.

When activation previously hit a gateway guard, re-observe the service before requesting another external restart: a new PID may already have the released protection active. Verify actual mount options, successful startup preflights and authenticated runtime readiness. Saved unit configuration alone is insufficient. Respect the guard without disguising or rerouting the blocked operation. Platform connection health is not proof of an actual user request/reply, voice capture or playback.
