# Managed credential refresh: ownership, offline tests and closeout

Use for long-lived session/runtime overrides that snapshot authentication at selection or rehydration time. This is an engineering/testing supplement; consult the Hermes skill and current source for host-specific APIs.

## Ownership before refresh

A pinned model/provider/endpoint does not necessarily pin its credentials. Trace every producer: typed selection, picker callback, persisted rehydration, explicit endpoint configuration and temporary internal overrides. Do not replace every nonempty key merely because a provider resolver can return another one.

Prefer explicit provenance carried from the point that knows ownership. A selection result can say that normal provider resolution owns its credentials; explicit endpoint/key branches default to non-managed. Carry that distinction through typed AND interactive consumers. Rehydrated non-secret routes can resolve managed credentials because their serialized representation has no explicit secret. Inspect the actual sanitizer rather than adding secrets or new persisted fields casually.

For managed overrides, resolve the current key and pool together on every relevant runtime resolution. Refreshing only the key can retain an obsolete pool; refreshing only the pool can leave the initial request on a revoked token. Preserve pinned route/model fields. Fill missing endpoint/API-mode fields when an earlier rehydration attempt failed, without overwriting explicit route values. On auth-resolution failure, fail closed rather than silently reuse stale managed credentials or borrow another provider's key. Inspect existing token fingerprint/cache invalidation before introducing new cache machinery.

## Vertical behavioral tests

1. Persist a non-secret route in a real temporary session store, construct a new runner/store, and rehydrate with synthetic old key/pool.
2. Change the resolver's current state to a synthetic fresh key/new pool. Call the actual session runtime resolver. RED must show old versus fresh key, not a missing attribute or fixture error.
3. Implement the minimal ownership-aware refresh; verify GREEN.
4. Exercise real typed command → switch logic → stored override → runtime resolution. Mock auth/network/catalog boundaries, not the switch being tested. Repeat through the picker callback.
5. Characterize explicit endpoint keys, unmarked explicit key/pool overrides, pinned route preservation, credential removal and failure handling. Already-green guards are characterization coverage, not new behavioral RED.
6. Test initial auth failure followed by recovery with a persisted route lacking endpoint/API mode. A fresh key alone is insufficient if its transport fields remain null.
7. Run existing routing, persistence, credential-pool/provider-boundary and primary-restore tests using the repository's current canonical wrapper.

## Reviewed-gap repair: cached consumers and failure provenance

Read the independent report and its exact snapshot before editing; reproduce against current bytes. Preserve the original candidate and distinguish fix-agent edits from implementer-owned changes. Treat these as separate vertical slices:

- **Unchanged token, replacement pool:** run the real gateway agent path repeatedly under one session with identical routing/token and independently replaced pool objects. Record the pool at `run_conversation`, not only at runtime resolution. Assert one constructed agent, the same frozen prompt, and `consumed_pool is expected_pool` on each turn. Equal-valued `SimpleNamespace` fixtures compare equal even when different objects; list equality can produce a false GREEN. Include pool removal when relevant. Do not invalidate every turn because the resolver creates a new pool instance.
- **Provider/fallback boundary:** refreshing a primary pool must not attach it to a cached fallback client's provider/endpoint. Trace restoration ordering and token-derived client/header state; exercise the active fallback case rather than claiming a guard alone proves it. A provider/base-URL check is a candidate strategy, not universal proof that all runtime fields are coherent.
- **Transient switch failure:** exercise real command handler → switch resolver → override write. Make same-provider auth resolution raise while model validation would otherwise accept. Require a safe failed switch with unchanged managed override, or preserved managed provenance if retaining a successful selection. Restore the resolver and prove the next turn obtains fresh key/pool; also retry the selection. Initialize the temporary session and user-activity clock before seeding the override—real inactivity recovery can legitimately remove an override with an unknown/old clock. A fixture failure is not a second production defect.

A test corrected after its first RED must still reproduce the intended defect with the corrected setup. Keep scaffolding/fixture failures separate from behavioral RED evidence.

## Async responsiveness at actual consumers

Synchronous managed resolution may acquire auth-store locks or refresh OAuth. Audit callers, not just the resolver definition: inbound context-reference preprocessing, image-mode routing, background startup and hygiene metadata/compression can all reach it. Keep the change bounded: offload synchronous resolution at the affected async boundary, preserving kwargs and context propagation. A synchronous image-routing helper can remain synchronous when its async caller offloads the helper. Already executor-owned agent work needs no duplicate offload.

Use a controlled blocking resolver with `threading.Event` pairs. The resolver sets `entered`, waits for `release` with a finite safety bound, and records whether it timed out. An async heartbeat waits cooperatively for `entered` and sets `release`. Inline resolution prevents the heartbeat from running and deterministically fails; offloaded resolution lets it complete. Also record worker thread IDs and assert the real managed resolver was reached, so a swallowed exception/early return cannot falsely pass. Release events and cancel/await helper tasks in cleanup. Use generous safety bounds under loaded CI; the event handshake, not submillisecond timing, is the behavioral contract.

Run whole real preprocessing/image/background callers with downstream I/O mocked. If massive unrelated setup prevents a tight hygiene repro, AST-extracted exact production statements can supplement coverage; label that evidence explicitly and run the existing full hygiene tests too. An AST harness is not full caller integration. A `to_thread` spy alone is weaker than a heartbeat assertion.

If expanded hygiene tests fail with `get_model_override()` returning nested `MagicMock` values interpreted as providers, compare those exact failing identities against unchanged release source in the same offline environment before labelling them preexisting. A baseline that passes while the candidate fails requires diagnosis: a newly exercised managed-refresh branch may expose an underspecified fixture. When the test intends no session override, set `runner.session_store.get_model_override.return_value = None` explicitly. Rerun whole hygiene callers as well as the new heartbeat tests. Do not weaken production auth checks, skip the failed tests, or claim they were baseline failures merely because the cause is a mock.

## Network isolation before the first run

A sanitized environment is not an offline guarantee. Existing model-discovery tests may probe localhost and replace expected fixture catalogs with a host's real model inventory. Read fixture seams early. Install rejection at the network boundary before RED; preserve explicit mocks, and raise a clear connection error for unmocked INET connections rather than synthesizing successful provider responses. Keep a validation-only blocker outside the candidate diff when no production/test-fixture change is requested.

For a pytest plugin loaded from a temporary directory, verify how the canonical wrapper forwards Python paths and plugin flags. In code importing Hermes CLI modules, a spaced `-p plugin_name` can be scanned as Hermes's profile option. The demonstrated pytest form `-pplugin_name` avoids that argv collision. Inspect current parsing before adopting this workaround elsewhere; do not create a profile to satisfy a test-plugin argument.

Read per-file outcomes and collection/setup errors, not just an aggregate passed/failed line. Separate network-dependent diagnostic runs from the final offline gate, retain their logs, and do not call a run clean when test modules never executed.

## Bounded closeout

Reserve calls for final unchanged-source verification, complete diff review including new files, canonical-worktree status, full base SHA and requested SHA-256 manifests. Optional broader suites should not consume the requested hash/review deliverables. Record exact commands, counts, exits and log paths incrementally. If interrupted, distinguish verified tests from missing manifests, pending independent review and unperformed release actions. An uncommitted sibling candidate is not installed or activated gateway behavior.
