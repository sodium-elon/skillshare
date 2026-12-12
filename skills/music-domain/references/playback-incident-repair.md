# Wrong-selection incident diagnosis and repair handoff

Use when John reports wrong music, repeated playlist failure, or asks to fix the system rather than choose another record.

## Evidence ladder

- John's physical report establishes what he hears; contradictory player metadata does not override it.
- Alexa history containing the requested command establishes receipt/history only. An empty response supplies no selection identity or rejection reason.
- A player marked `playing` may describe an old queue. Inspect title, artist, media-position timestamp, last update and command correlation together. A recent entity update alone does not make its media fields fresh.
- A live catalog page proves catalog identity/availability in the inspected storefront, not successful Alexa name resolution.
- For a playlist, compare fresh observed tracks with its inspected tracklist. A match supports but does not uniquely prove playlist identity; absence from a partial list is inconclusive.
- Read the current verification implementation before proposing a fix. Deliberately conservative playlist verification is not by itself the cause of wrong playback. Distinguish a verification limitation from a selection/transport defect.

## Read-only investigation

1. Preserve the current request, original constraints, attempted commands and actual reported outcomes. Count retries across turns, not per message.
2. Inspect target state and available correlated Alexa history using supported read-only tools. Do not replay old commands to generate diagnostics.
3. Compare resolver output, spoken command construction, dispatch receipt and telemetry freshness. Investigate account/storefront, ambiguous playlist names or active skill handling as hypotheses, not established causes.
4. Check source ownership and repository instructions before editing. A repair request authorizes investigation; do not assume permission for account changes, production deployment, gateway restart or speaker tests.
5. Source fixes require regression tests and real output. A passing test does not establish that the Echo now plays the right music.

## Consultation and durable handoff

When asked to consult Ria Sunn, use an available supported consultation mechanism. If asynchronous repair is needed, a shared Kanban task can provide durable ownership. Discover current commands with `hermes kanban --help`, `create --help`, and `dispatch --help`; verify the intended profile's identity rather than assuming a profile name forever.

Include symptoms, inspected evidence, paths, original constraints, already-tried alternatives, hypothesis/unknown distinctions, acceptance criteria and side-effect boundaries. Keep credentials and irrelevant personal data out. An investigation-only handoff should not contain executable replay instructions.

Verify task creation and worker state separately: `ready` is queued; `running` plus a spawned worker is started; neither means diagnosis or repair is complete. Use `hermes kanban show TASK_ID` and available logs/results to inspect progress. Before claiming success, independently read back reported changes and test evidence. Report whether a fix is source-only, deployed, device-verified or physically confirmed.

Do not route a denied playback operation through delegation, CLI, HTTP or another tool. If a safeguard unexpectedly rejects an investigation-only operation, preserve the error as evidence and seek an explicitly supported non-playback escalation; do not obfuscate or resubmit the same denied operation through another channel. Do not turn a single guard error into a permanent claim that a tool is unavailable.

For delayed work, attach an actual notification or bounded follow-up in the originating conversation when supported. Do not promise an update without scheduling one, or describe a queued task as an active consultation. A status update is not a completed repair.
