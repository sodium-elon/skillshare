# Current-message provenance across persistent shell snapshots

## Trigger and authority

A specialist repeatedly sees an old message/event ID and its supported domain writer refuses to accept a linked authorization receipt. Clear user consent and valid machine provenance are separate facts. Treat this as an integration investigation, not another consent question. Preserve the exact request, date, item, operation and pending task; never manufacture a reference, edit authorization state or weaken the writer to make the operation pass.

## Trace the full execution boundary

Inspect the current transport event, gateway task-local context, subprocess environment construction, and actual command output. Do not stop at a correct environment dictionary: shell initialization, saved exports and wrapper scripts can overwrite it later.

A demonstrated failure chain was:

1. A local terminal instance captures a login-shell snapshot using `export -p` while handling the first turn.
2. A later genuine turn binds a new `HERMES_SESSION_MESSAGE_ID` ContextVar.
3. The subprocess-environment bridge injects the correct new value.
4. Bash sources the persistent snapshot after process creation and restores the first turn's value.
5. The domain CLI reads the stale ID even though the bridge's unit tests are green.

Before generalizing, inspect the installed implementation and backend. This mechanism was reproduced for a reused local terminal; it does not establish that remote, PTY or background paths share the same snapshot behavior.

## Minimal real reproduction

In an isolated temporary Hermes home and working directory:

```python
from gateway.session_context import set_session_vars, clear_session_vars
from tools.environments.local import LocalEnvironment

first = set_session_vars(platform="telegram", chat_id="fixture", message_id="first-turn")
terminal = LocalEnvironment(cwd=temporary_directory)
try:
    a = terminal.execute('printf "%s" "$HERMES_SESSION_MESSAGE_ID"')
    clear_session_vars(first)
    second = set_session_vars(platform="telegram", chat_id="fixture", message_id="second-turn")
    b = terminal.execute('printf "%s" "$HERMES_SESSION_MESSAGE_ID"')
    assert a == {"output": "first-turn", "returncode": 0}
    assert b == {"output": "second-turn", "returncode": 0}
finally:
    terminal.cleanup()
    clear_session_vars([])
```

The caller supplies `temporary_directory`. These IDs are synthetic fixture labels, never live authorization references. Fixture teardown must restore prior ContextVars, the session-context engagement latch, async-delivery state and any logical working-directory context changed by the fixture; cleanup alone is not full test isolation.

Observe the exact second assertion fail before editing production code. Reuse the same terminal instance: constructing a new terminal for the second call hides the defect.

## Repair and regression matrix

Repair at the owning source boundary. Restore authoritative live identity after shell-snapshot loading and before the user command, or otherwise prevent snapshots from shadowing turn-owned metadata. Reuse the existing session-environment policy rather than creating a parallel identity system.

Required cases:
- Successive turns observe their respective message IDs.
- Explicitly cleared context cannot resurrect an older identity.
- Engaged-but-unbound context strips stale inherited identity.
- Never-engaged CLI behavior retains its documented fallback semantics.
- Ordinary user exports still persist between commands.
- Context values containing quotes, newlines and shell syntax remain literal; shell-quote generated assignments.
- Concurrent turns using the same terminal each see their own identity; test actual subprocesses, not only dictionaries.
- Multiline commands, failure exit status and applicable background/PTY paths retain their existing contract.

Keep changes narrow. A receipt repair does not authorize unrelated provider, importer, profile-policy or database changes.

## Baseline-aware verification

If broader tests fail, compare candidate and unchanged main using the same selection, ordering, collection mode and environment. A module passing alone does not disprove a full-collection failure. Reproduce the same failing identities on baseline before calling them pre-existing.

Inspect inherited environment contamination separately from product defects. If an inherited variable such as `HERMES_REAL_HOME` conflicts with a fixture's temporary-home assumptions, isolate only that variable for the test process and rerun the canonical command. Do not alter saved configuration or erase real credentials to make tests pass. Report scoped passes, interrupted runs and baseline failures separately; collected tests are not passed tests.

## Review, publication and live completion

Freeze the reviewed tree and verify that the published commit/tree matches it. A dispatched reviewer is not a verdict. Do not launch redundant overlapping reviews or repeatedly rerun unchanged suites merely to fill the wait; reserve a bounded review/publication path and use independently useful work in the meantime.

Verify reviewer assignment by reading the actual requested-reviewers list, not by trusting CLI exit status. If it is empty, inspect the explicit review-request endpoint. A collaborator-related rejection is a permissions boundary: do not grant repository access without authorization. Tagging the human in a PR comment is a disclosed signoff request, not successful reviewer assignment or proof of notification delivery.

Where git transport is unavailable but the authenticated GitHub API is usable, a Git Data API publication path can preserve provenance: create the changed tree against the verified base, compare its tree ID to the frozen local tree, create the commit with matching message/parents/author/committer metadata, compare commit IDs, create only the intended candidate ref, then read the ref back. Fail on base movement or mismatches; never use this to override a denied operation or force-update main.

Source tested, independently reviewed, published, approved, installed, gateway reloaded and live receipt verified are distinct milestones. After an authorized rollout, prove the genuine specialist channel's current receipt reaches the real supported CLI, then recover only the exact authorized domain tasks and read back their results. Fresh-process success alone is not evidence that an already-running gateway loaded the fix.
