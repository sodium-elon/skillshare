# Native plugin policy repairs: discovery, context, receipts

## Trigger and scope

Use for reviewed plugin gaps involving authorization hooks, dispatch receipts,
command contracts, or lifecycle logging. Load `hermes-agent` for current host
contracts and `test-driven-development` for execution discipline. Consult live
host source rather than assuming hook arguments are forwarded to handlers.
Keep repository repair separate from profile installation, transport changes,
parent-owned guidance, playback, restart, commit, and deployment.

## Vertical verification recipe

1. Inspect initial dirty state and original review; reproduce current findings.
2. Start with a real host-dispatch regression using temporary profile home and
   the actual skill loader. Mock only the external effect/transport.
3. Verify behavioral RED before the minimal production fix; rerun GREEN.
4. Add discovery coverage through the host manifest scanner and loader, not
   a fabricated manifest plus direct `register()` call. Check hooks, toolset,
   registered schema, and exposure controls relevant to the request.
5. Repeat separate RED→GREEN slices for receipt validation and log correlation.
6. Run the parent integration cases and full repository suite after the last
   edit; distinguish dependency-gated skips from executed assertions. Check
   diffs and explicitly list files changed by this worker.

An incorrect test API (for example, calling a nonexistent registry getter) is
harness failure, not behavioral RED. Fix it before counting the test as proof.

## Host context is a boundary, not an assumed handler argument

In the inspected Hermes host, pre/post hooks received `session_id` and `turn_id`,
while ordinary registry dispatch forwarded session context without turn context.
Recheck this in the current host version. Adding `turn_id` to a plugin handler
alone cannot enforce per-turn policy when the host never supplies it.

Authorize a successful full skill load for `(session_id, turn_id)` at the pre-hook.
Missing/blank context must block. Validate skill identity, nonempty content,
success/readiness and absence of setup/error conditions. A handler's session
check is supplemental. Test next-turn denial through actual host dispatch, not
only a manually invoked observer. Avoid treating a reference-file read as the
full skill authorization event.

## Canonical commands and real receipts

Derive accepted command forms from the source-owned skill or shared contract;
do not invent grammar just to satisfy test parametrization. The music case had
six forms: song by artist, album by artist, playlist, songs by artist, shuffle
music by artist, and genre music. Tests must include each actual form and reject
unsupported variants.

Mock success fixtures must match the helper's actual JSON shape. A zero exit or
`{"ok": true}` alone is not an acceptance receipt. Validate matching target and
command, the required acceptance kind, no error, and no contradictory empty
`affected_entities` when present. Exercise wrong identity, failed acceptance,
explicit error, malformed/empty JSON and nonzero exit. Do not fix inherited
transport behavior outside the authorized scope or pretend wrapper tests prove
transport semantics.

Accepted dispatch remains audibility-unverified. Neither the helper nor tests
may upgrade it to confirmed physical playback.

## Same-turn, same-request lifecycle binding

Bind `--status dispatched` logging to a positive supported-tool receipt in this
host turn, not a session-wide or generic earlier receipt. An optional
`request_ingestion_key` tool argument can correlate it with the logger's
`--request-ingestion-key`; playback without that key need not authorize logging.
Test missing receipt/key, mismatched request, other session/turn, successful
binding and failed retry. Invalidate a prior receipt on each new dispatch attempt
and on failure. Observe only the supported tool's validated result, not generic
HA service success.

Screen both terminal shell forms and `execute_code` literal subprocess argv.
Literal AST inspection can find list-based argv without executing code; a regex
looking only for `--status dispatched` misses `['--status', 'dispatched']`.
Tests should cover shell strings, equals-style flags and literal argv. Do not
claim that literal screening analyzes arbitrary computed/obfuscated programs.

## Narrow cooperative screening

Block ordinary generic HA start/play services, Spotify/MCP play, raw HTTP/code
and direct-helper invocation. Preserve simple read/search/diff/test commands
that merely mention helper filenames or playback tool names. Do not whitelist a
compound command just because its first executable is read-only. Document this
as cooperative policy enforcement, not an adversarial sandbox.

## Evidence boundary

The session's final repository gate returned 118 passed and 7 PostgreSQL-DSN
skips; the parent's six real-host command integration tests were green. These
are historical mocked-transport results, not current production availability,
audibility, deployment, or authorization to replay a historical request.
