# Publication delivery, stale evidence and aging test fixtures

## Trigger

Use for small source repairs handed to a named coding profile, especially when the user asks where the PR is, or when a convergence audit mixes historical deployment receipts with an open dependency candidate.

## Async publication closeout

1. State the deliverable in the handoff: a tested, independently reviewed, published PR, the direct URL, exact head, requested reviewer and hosted-check state. A process handle is evidence of dispatch only.
2. Keep ownership singular. Do not edit, stage or publish a candidate concurrently with its active owner. Inspect the current phase from actual execution records when the user asks for progress.
3. Track implementation, tests, independent review, commit, push and PR creation separately. Once the prerequisite gates pass, close the authorized publication steps instead of ending repeatedly with “publication remains.” Do not invent a blocker when no concrete failure has been observed.
4. At owner completion, check the expected report exists. A successful launcher exit does not prove the agent honored its output contract. If missing, inspect the actual final log and returned artifact paths; valid evidence elsewhere is recoverable, not automatically a failed implementation.
5. Verify file hashes against the approved review snapshot, remote branch/head, PR state and live requested-reviewer list. No PR means there is nothing awaiting human review. Hosted CI may still be pending on a real published PR; label it separately.
6. Deliver the URL as the primary handoff. If blocked, identify the failed command/gate and preserved candidate. Do not substitute a list of green tests for the missing review artifact.
7. Respect a new instruction that pauses operational work. Skill-library maintenance is not permission to resume a background publication or release, even if a completion callback arrives.

This is a closeout contract, not a reason to add new coordinators, recurring jobs or publication frameworks for one manual task.

## Workflow-only revision differences

- Recheck authoritative main and the immutable delta from the receipt's original revision. A workflow-only delta can leave all declared runtime inputs and distribution bytes unchanged.
- Verify complete inventories as well as existing hashes: additions and removals count. Keep declared source, built output, dependency and process-memory scopes distinct.
- Preserve original source/build revision, timestamps and historical observations. Append a separately dated source-equivalence/current-runtime observation after verifying its scope, with exact preimage backups and readback. Do not restamp old artifacts as newly built.
- Approval of a report's narrow “reconcile evidence and verify isolated candidate” request does not authorize merging its linked PR, rebuilding production, restarting a service or publishing a package.
- Explain what evidence supports: matching runtime bytes plus stale observations establish an incomplete evidence closeout. They do not establish why every prior sync omitted it, nor prove someone reverted files.
- Updating receipts does not automatically repair the monitor's interpretation. Report that boundary honestly; do not suppress unresolved candidate failures or silently mark all project provenance verified.

## Aging future-date fixtures

A CLI test intended to exercise a mocked connection error can start failing when its literal departure date becomes past. Real model validation then rejects the input before reaching the mock, producing a validation/search error instead of the intended connection error.

Minimal repair:

1. Run the existing test unchanged and capture the assertion failure. Confirm the real validation ordering and inspect the actual error classification.
2. Follow existing project clock/date conventions. Replace the expired fixture with a relative future date, or use an already-established frozen-clock fixture when deterministic dates are required. Match the production validator's local/UTC date semantics; an appropriate future buffer avoids incidental midnight boundaries.
3. Preserve transport mocks and all original error-code, log-path and file-existence assertions. Do not weaken production date validation, change expected error classes, skip the test or replace the date with another eventually-expiring literal.
4. Run targeted GREEN, the enclosing test module and the authorized offline suite, plus formatting/lint. If another failure appears, compare it with unchanged main under the SAME environment before classifying a regression.
5. Keep a test-only repair isolated from a separate dependency PR. Publish the correction through its own normal review path; neither green tests nor chat approval of verification confers merge/release permission.

## Offline network namespaces with local server tests

Where Linux user/network namespaces are available and appropriate, isolated tests can use a fresh namespace to prevent unintended external provider calls. Local HTTP/MCP fixture tests still need loopback:

```bash
unshare -Urn sh -c 'ip link set lo up && exec .venv/bin/python -m pytest tests/ --ignore=tests/search/ -k "not test_search_dates_round_trip"'
```

Adapt paths/exclusions to the actual repository and authorized suite; this example is not a universal test command. Verify the namespace's interfaces/routes rather than assuming isolation. A fresh namespace has no host external interface; enabling only its loopback permits local fixtures without enabling external Google/provider access. These capabilities and binaries are prerequisites to discover, not permanent assumptions.

If an initial isolated run fails because loopback was down, repair the test environment and rerun. Do not change application code or disable local integration tests to accommodate the runner mistake. Report both attempts and distinguish deliberate live-network exclusions, passing assertions and dependency warnings. Existing production dependencies and live build destinations must remain untouched.
