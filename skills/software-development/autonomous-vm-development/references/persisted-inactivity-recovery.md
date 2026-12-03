# Persisted inactivity recovery at request boundaries

Use for session-scoped temporary settings and cached fallback recovery in long-lived gateways. This is a design/test checklist, not certification of any particular implementation or deployment. Verify current source, review results and runtime activation separately.

## Forensics: failover versus persisted selection

Inspect the original profile configuration and runtime logs first; conversation
history is secondary context, not proof of current configuration. Extract only
non-secret model/provider/fallback fields. Establish what the FIRST API call used,
then look for an actual fallback activation or explicit `switch_model` event.
Correlate the switch timestamp with config mtime and the relevant typed-command
or interactive-picker handler. A simultaneous picker-handler trace and config
write supports a persistence-path explanation, not identification of who clicked.
Treat account-credit errors separately from the selection mechanism.

Check the authoritative live docs AND the installed implementation: picker
defaults can change across versions. Inspect both paths and the loaded config
merge/defaults, not just a helper's fallback literal. Repairing config alone does
not remove persisted per-chat overrides or cached agents. Conversely, a log saying
“OpenAI client” may name an SDK speaking to another provider; inspect provider,
base URL and model rather than inferring OpenAI inference from the client class.

## Read the actual path before designing the clock

Inspect persisted routing/session entry serialization, generic activity updates, inbound authorization, slash-command dispatch, interactive selection callbacks, busy-slot admission, canonical session/topic routing, override rehydration, cache reuse and post-turn fallback handling. A helper that passes isolated tests but is never reached by the real dispatcher is not an integrated slice.

Generic `updated_at` / `last_active` is not a user-instruction clock: session lookup may advance it for the very message deciding expiry, and assistant/tool/internal/background work can also refresh it. Persist a dedicated real-user timestamp only at authenticated user ingress. Exclude internal completions, assistant writes, cron, startup recovery and compression; inspect how each producer is actually marked rather than assuming role=user proves human activity.

## Invariants to resolve explicitly

- Compare with the PREVIOUS persisted user timestamp before advancing it. Strictly greater than 24 hours means exactly 24 hours preserves the override.
- Preserve timestamp provenance through queued delivery/replay; decide whether platform message time or gateway receipt time is authoritative. Do not silently replace arrival time with later processing time. Prevent an older queued event from moving the clock backward.
- First-ever slash commands may run before a session entry exists. A store method that silently ignores missing entries can lose the clock for a newly persisted override. Test this real path.
- Topic/pinned/compression routing may change the canonical session. Associate activity with the final session without refreshing unrelated sessions or interpreting compression as new user activity.
- Never evict or reset a running agent. If a real user gap is detected while busy, persist pending recovery before advancing the clock, then consume it at the next safe boundary. Otherwise advancing the timestamp can erase evidence of the gap, especially across a crash.
- Distinguish the handler-owned pending sentinel from a genuinely running agent. Test after slot claim and before rehydration/cache reuse. Decide whether pending recovery also applies to an internal continuation starting the next turn.
- Clear both persisted and in-memory temporary override, stale switch notes and resolved-model cache, and evict cached fallback even when no explicit override exists. Do not rewrite configured primary during automatic fallback or expiry.
- Ordinary typed commands and interactive callbacks must agree on temporary defaults. Explicit global changes remain configured after temporary state is cleared. Preserve CLI policy separately if only gateway behavior is changing.
- Legacy sessions without a trustworthy user clock need an explicit migration/unknown-time policy; do not infer human activity from an arbitrary generic update timestamp. One conservative option is a single primary-first bootstrap on the first real instruction after upgrade, followed by normal inactivity accounting. Document that this may clear an unaged legacy trial early, rather than claiming its age was proven.
- A new explicit selection must supersede pending recovery from before that selection. Otherwise first-clock bootstrap or a deferred expiry can immediately erase a fresh choice on the next message. Test reselection of the same model too; an early return on equal override values must not accidentally retain stale pending recovery.
- Creating a routing entry solely to persist a first `/model` command must not reset or replace an existing busy conversation. Inspect normal session-reset behavior before reusing `get_or_create_session` in a command handler.

## Vertical test sequence

One behavioral RED→minimal integrated GREEN at a time:

1. Typed command leaves temp-home config unchanged; picker shares that contract; explicit global writes config.
2. Real user timestamp survives store reconstruction while generic routing activity advances independently.
3. Exact boundary, just-over-boundary and recent-session preservation.
4. Gap while busy changes neither live override nor client; fresh store/runner still consumes pending recovery later.
5. Real dispatcher processes expiry BEFORE command handling; first-created sessions record activity too.
6. Handler-owned safe boundary recovers before compression/model resolution/cache use.
7. Restart with persisted stale override; cached fallback WITHOUT override; synthetic events do not extend the clock; global primary remains intact.

Use a real temporary session store, covering its canonical database path and any serialization fallback, not only MagicMock methods or manual object mutation. Reconstruct the store and runner, then exercise the resumed request; checking only the serialized dictionary is not enough. Inject only external model/network execution. A missing-method AttributeError is scaffolding RED, not proof that the original expiry bug was behaviorally reproduced. Shared-path tests that already pass are regression coverage, not additional RED cycles.

## Early-return command normalization regression

A real gateway failure placed `_record_session_user_instruction(event, _quick_key)` before Telegram topic recovery. Agent turns and `/model` normalized later, but `/help` returned before that path. Activity refreshed the old raw topic instead of the active recovered topic, falsely expiring its override on the next request.

Minimal repair: preserve raw `_quick_key` for its existing update/clarify/approval and running-guard consumers; derive a separate activity key using `_normalize_source_for_session_key(source)` followed by `_session_key_for_source(...)`, then record only that key before early dispatch. Do not mutate the inbound source or update both clocks. Keep canonical running/sentinel safety in the existing activity helper.

Regression recipe:

1. Use a real temporary `SessionStore`; create distinct old-topic and active-topic entries with known user clocks and overrides. Keep a populated old-topic entry so accidental raw-session mutation is observable.
2. Stub only topic recovery to return active-topic and the help response handler to avoid unrelated response formatting. Call actual `_handle_message` with `/help` at 23h.
3. Assert actual help dispatch, active-topic clock advanced, raw-topic clock unchanged, and inbound source untouched. Run this BEFORE source repair; the expected RED is the unchanged active clock, not a fixture/setup error.
4. Dispatch another request at 25h; the demonstrated scenario used another `/help`. Assert both persisted and in-memory overrides survive, no recovery is pending, and only the active clock advances. This proves the early-return-command path, not a normal agent inference turn.
5. Separately queue recovery with a >24h gap, then call `set_model_override` with the EXACT sanitized persisted override. Reconstruct the store and assert pending recovery is gone, `consume_model_recovery` returns false, and selection remains. This characterizes the existing equality guard: equal values may still require a save to cancel pending recovery.
6. Run focused model/session tests plus running-agent/sentinel race tests after the final edit; report RED separately from already-passing characterization coverage and hash every edited file, including initially untracked tests.

## Async ingress and normalization offload contracts

A correct canonical topic key can still introduce an architectural regression if
its resolver is called on the gateway loop. Inspect the resolver's implementation
and existing callers before adding a new ingress call site. A normalizer may read
SQLite despite its innocuous name. Preserve the established offload pattern:

```python
activity_source = await asyncio.to_thread(
    self._normalize_source_for_session_key, source
)
activity_key = self._session_key_for_source(activity_source)
```

This keeps the original inbound source and raw dispatch key intact while using
the resolved activity lane. Threading the normalizer does not automatically
thread the subsequent user-clock writes: inspect the new persistence helper and
its callers separately. Any offloaded state mutation still needs the existing
busy/sentinel, pending-recovery and new-selection invariants; moving work to a
thread is not permission to drop those guards.

Verification sequence:

1. Run the repository's async-DB/offloaded-helper guard before publication. In
   Hermes, inspect `tests/gateway/test_async_session_db.py`; the relevant guard
   detects bare calls to helpers whose bodies are exempt only because callers
   are required to offload them. Do not exempt the new call or weaken the test.
2. Reproduce the exact guard failure, apply the minimal await/to-thread correction,
   then run the complete guard file and actual command/topic dispatch regressions.
   Behavioral model tests alone can pass while this architectural contract fails.
3. Where a new offload boundary is introduced, exercise real dispatch with a
   controlled resolver/store and inspect execution context when necessary. Retain
   activity timestamp provenance and safe admission behavior across the await.
4. Freeze final bytes and review the changed scope. If a broad run previously had
   one new guard failure plus many passes, keep that as a failed historical run;
   report the subsequent passing guard/affected-area gate separately. Do not call
   the old broad run green or classify the new guard failure as inherited.
5. A correction made after Git publication is a new source revision. Verify its
   review, commit and remote-main equality before installation, then prove scoped
   activation and an actual provider/model request. Neither publication nor a
   passing follow-up test completes an authorized deployment by itself.

## Bounded verification and durable backup

Start with the exact edited worktree and interpreter. Preserve configured test-selection semantics when clearing pytest `addopts`: if the project normally excludes integration tests there, explicitly retain `-m 'not integration'` in a replacement command. Removing runner options must not silently enable live-service tests. Capture a comparable unchanged-baseline run before calling broad failures regressions; compare failed test IDs rather than totals. Keep focused passing gates distinct from a larger suite with inherited failures, and do not repair unrelated environment problems merely to turn that larger suite green.

For routing-state changes, back up the authoritative database consistently using SQLite's backup API, not just a raw copy of a WAL-backed file or its legacy JSON mirror. Keep rollback snapshots outside source and active discovery trees. Preserve unrelated installed edits by hash before and after scoped installation. Authenticated readiness proves service availability; actual provider/model request logs are needed to prove primary-first inference. Neither isolated tests nor health responses prove speaker behavior or authorize an unsolicited audio probe.

When an automated verification notice repeats, honor an explicit rerun request with one fresh, direct command against unchanged candidate bytes. Report actual exit status and separate code verification, pending review and pending deployment; do not infer the notice's internal root cause or rewrite already-passing code merely to silence it.

## Broad-suite deltas, stateless handlers and mock contracts

Treat a broad run as a snapshot, including source used by introspection tests.
Do not let a fix worker edit the same worktree while pytest is importing or
executing it. Python can execute previously imported code while `inspect.getsource`
reads newer file offsets: AST/substring checks may then inspect the wrong function.
This is not evidence that the unrelated function regressed. Reproduce in a fresh
process against frozen bytes; retain the mixed-version log as diagnostic evidence,
not a final pass/fail gate. Any subsequent production edit requires fresh relevant
verification and a matching independent review snapshot.

When the broad suite exposes additional failures:

1. Extract exact failed test IDs and read their assertions/tracebacks. Compare with
   an unchanged baseline in the SAME environment. If the result depends on test
   order or ambient routing state, rerun the same affected file group on both
   baseline and candidate; an old aggregate count alone cannot classify it.
2. Reproduce candidate-only failures before repairing. New lifecycle hooks can
   affect busy queues, clarify-answer bypass, update prompts, photo follow-ups and
   `/status`, even when focused model tests pass. Include these early-return paths.
3. A stateless/minimal handler may legitimately have no session store. Make the
   optional activity hook a no-op there, while real persisted sessions still use
   the complete recovery path. Do not turn a lightweight control command into a
   storage initialization requirement merely to support the new clock.
4. A new mocked `note_user_instruction` method returns a truthy `MagicMock` unless
   explicitly stubbed. That can falsely signal expiry and evict a cache whose
   unrelated invariant is under test. Give existing non-expiry fixtures an explicit
   `False` return, leave their assertions intact, and keep recovery tests on real
   temporary stores. Do not special-case mocks in production or disable expiry to
   manufacture green tests.
5. Keep focused policy tests, cross-cutting regression tests and the broad baseline
   comparison separate in the report. If known baseline failures are deselected,
   name the exact IDs/reason and preserve the raw failing baseline log. Do not
   exclude an entire affected module, suppress new failures, or call a selected
   gate the whole clean suite.
6. Freeze again after fixes. Complete the necessary final run before release,
   compare review hashes with current files (including newly modified fixtures),
   then resume the already-authorized Git/install/activation work. Do not dispatch
   overlapping reviewers merely to occupy waiting time; a superseded result is
   snapshot evidence, not an additional independent approval.

## Publication gates and cosmetic changes

Stage the explicitly intended candidate files before the final cleanliness check.
`git diff --check` alone does not inspect untracked new tests/docs;
`git diff --cached --check` after staging does. Remove trailing blank lines and
finish other formatting before freezing review hashes. A reviewer saying its diff
check passed is not a substitute for checking the actual proposed index.

Keep the release sequence fail-stop. A shell command such as a Python check/commit
script followed by independent push commands can return an overall zero status
because the later push succeeded without publishing anything. Use one checked
subprocess sequence, or explicit success chaining, so check/commit failure prevents
push. Verify the new commit exists, contains the reviewed file set and parent,
and equals the intended remote branch before claiming publication.

If a cosmetic fix is necessary after approval, keep re-review proportional: use
the approved indexed bytes as the prior snapshot, verify their recorded hashes,
prove the new bytes differ only by the specified whitespace normalization, compare
ASTs where applicable, and verify all other reviewed hashes are unchanged. Obtain
fresh approval/hash evidence for that changed scope and rerun its relevant tests;
do not restart broad semantic review or add unrelated cleanup. Re-stage the fixed
file before checking and committing. Neither staged files nor a newly created
repository is evidence of a completed release.

## Scope and closeout

When the installed repository is dirty and the user names its HEAD as the base, create the exact sibling worktree from that HEAD; do not substitute remote main, copy dirty files, stash/reset the installed checkout, or invoke live consumers. Use the requested interpreter with cwd/import resolution in the candidate. Parent-owned Git/deployment remains out of scope.

Keep an incremental command/result ledger and reserve budget for final GREEN, regression gates, docs, final diff and SHA256 manifest (including untracked tests). Consolidate coherent multi-file patches instead of spending a tool call per tiny replacement. Every later production edit invalidates earlier GREEN as final evidence. If stopped, report the latest patch as UNVERIFIED and list missing requirements; do not present the candidate as deployable.
