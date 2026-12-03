# Stale WAV requests replayed through Sessions API history

## Durable failure class

A synchronous file consumer can still receive stale work if its request transport
reuses a durable conversation containing previous temporary-file instructions.
Investigate persisted history before assuming a live busy queue or bad capture.
Session compression/rotation makes this especially important: the fixed root ID
can retain pending user rows while assistant completions live in child sessions.

## Proven incident and source boundaries (2026-10-09)

Read-only inspection of music `state.db`, session `20261009_071255_6b9b6c`,
showed user message 3390 containing five WAV requests. Tool result 3392 reported
four missing files and one successful transcription. The `voice-stack` root was
marked `end_reason=compression`; its final five rows were consecutive user inputs
(869, 933, 1839, 3276, 3336).

Running actual `agent.agent_runtime_helpers.repair_message_sequence` against
copies of those SQLite rows performed four merges and produced content
BYTE-IDENTICAL to message 3390. This proved durable history replay, not five
fresh concurrent recordings. The helper was invoked without an agent/model run,
with network blocked, and SQLite opened using `file:...state.db?mode=ro`.

Trace these seams in current source rather than assuming line numbers:
- Plugin `sessions_api.complete`: fixed/default session selection and SSE handling.
- API `gateway/platforms/api_server.py`: `_conversation_history_for_session`,
  `_handle_session_chat_stream`, `_run_agent`; inspect root versus effective IDs.
- Core `repair_message_sequence`: merges consecutive plain-text user messages.
- Plugin pipeline: callback invocation and `_finalize_recording` in `finally`.

## Investigation and strict-TDD recipe

1. Inspect installed `~/.hermes/plugins/voice_stack` first: symlink versus copy,
   relevant file equality and owning gateway status/PIDs. Discover the actual
   versioned repo under `/home/john/projects`; do not default to a `/tmp` worktree.
   In this incident it was
   `/home/john/projects/hermes-voice-ha-integration.workspace/hermes-voice-ha-integration`.
2. Inspect branch, dirty files and existing edits before touching anything.
   Preserve WIP; coordinate shared `__init__.py` edits with the parent worker.
3. Inspect incident AND root/parent session rows, ordered by message ID. Check
   consecutive user rows, compression children, tool errors and actual paths.
   Distinguish durable pending history from in-memory gateway admission backlog.
4. Replay the pure core repair on copied rows and compare to incident content.
   Do not mutate DB, delete sessions, start DJ, transcribe personal audio, or
   trigger HA merely to prove a history bug.
5. RED: seed a hermetic receiver with four expired pending WAV bundles in the
   reused session; send a current valid temporary WAV through the REAL client
   and prompt builder. Assert receiver input contains only the current bundle.
   Test both implicit default and explicit reused session names, and repeated
   handoffs. Watch the stale-input assertion fail before implementation.
6. GREEN: isolate recorded DJ bundles in fresh per-call sessions. Keep ordinary
   music text, Alexa threads, other profiles and provenance behavior unchanged.
   Recognize the actual structured bundle (DJ role, music route, audio path),
   not every music-profile request or an arbitrary mention of a WAV.
7. Next vertical RED/GREEN slice: EOF, `done`, or unsuccessful completion must
   not count as a successful synchronous recorded turn. Require the API's
   successful `run.completed` receipt; always close the response.
8. Next vertical slice: reject a missing recording before creating/submitting a
   gateway session. Cover failure cleanup/no retry and text/profile preservation.
9. Run affected regressions after each slice, then canonical full hermetic
   `python -m pytest -q -o 'addopts=' tests/`, followed by final diff review.
   Preserve direct output and exit status; report commands and exact RED reasons.

## Implemented scope and evidence

Repo repair touched `plugins/voice_stack/sessions_api.py`,
`plugins/voice_stack/music_handoff.py` and new
`tests/test_recording_sessions_api.py`, not `__init__.py` or core.
Fresh `voice-music-<UUID>` sessions override even explicit session names for
recorded bundles only. WAV availability is checked before transport; successful
completion is required. Existing sportscoach receipt WIP was preserved.

Observed vertical RED results: 2 stale-replay failures, 3 missing-successful-
completion failures, 1 missing-recording transport failure. Final full suite:
496 passed; focused client/handoff/provenance suite: 67 passed. These are
historical evidence, not counts to hard-code into future assertions.
No commit, push, merge, deployment, restart, session deletion or playback occurred.

## Limitations that must be reported

- Fresh recorded transcripts omit previous short-term conversation context;
  contextual follow-up support must transport deliberate bounded context, not
  revive old file instructions. Ordinary text conversation remains persistent.
- A simulated receiver reading a real temporary WAV proves client isolation and
  file availability, not real DJ transcription, Jev semantics or audible music.
- Client failure/disconnect does not prove server executor cancellation. Pipeline
  cleanup on failure may remove a WAV while server work continues; isolation
  prevents later replay, not that independent cancellation/lifetime problem.
- Repo green is not installed/live. Verify deployment and loaded process only
  within explicit authorization; an unchanged PID is consistent with no restart.
- If a verification notice repeats despite a successful direct run, one fresh
  relevant unpiped pytest run supplies evidence. State output/exit status and
  scope; do not speculate about tracker internals or make unrelated code edits.
