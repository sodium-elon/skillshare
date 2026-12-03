# Gateway override credential lifetime investigation

## Symptom class

One channel has a saved model/provider/base_url override and repeatedly hits provider quota/fallback failures; another channel on the same gateway uses defaults successfully. Matching model names and endpoints do not establish matching credential state.

## Observed code mechanism

Locations below describe the examined snapshot; locate symbols again in newer versions rather than trusting line numbers.

- `gateway/run.py::_rehydrate_session_model_override` (16579–16631): once an override is in memory, rehydration returns. Initial hydration resolves provider credentials and stores both the key and pool object alongside routing intent.
- `_resolve_session_agent_runtime` (3952–3972): an override with an API key returns immediately. Without an override, resolution reaches `_resolve_runtime_agent_kwargs` (3986), which invokes the normal runtime provider resolver.
- `_resolve_runtime_agent_kwargs_for_provider` (2057–2075) calls `resolve_runtime_provider(requested=provider)` WITHOUT forwarding the saved URL as `explicit_base_url`. The stored URL is retained separately by rehydration.
- `hermes_cli/runtime_provider.py`: `_resolve_explicit_runtime` executes before pool selection (1664–1672); its Codex branch (1400–1418) can use singleton credentials and return no pool. That branch matters only when an explicit URL/key actually reaches the resolver. Default resolution loads/selects a pool at 1694–1699.
- `agent/credential_pool.py::load_pool` (2491–2554): reads disk, seeds/normalizes entries, may WRITE auth storage, and returns a new pool. A previously captured pool does not automatically gain every newly added disk entry.
- `agent/agent_runtime_helpers.py::restore_primary_runtime` (1262–1344): mismatched-provider pools are reloaded, but a stale same-provider pool can remain and be reselected. A restoration log alone does not prove current disk membership was loaded.
- `agent/agent_init.py` (932–977) constructs the client from supplied credentials and derives Codex headers even when base_url is explicit. `agent/auxiliary_client.py::_codex_cloudflare_headers` (731–767) derives the account header from the token. `run_agent.py::_swap_credential` (4596–4624) rebuilds headers and client after rotation.
- `_agent_config_signature` fingerprints the resolved key, but this cannot detect disk credential changes when override resolution keeps returning the same stale key. Cached-agent reuse therefore needs examination as well as fresh construction.

## Safe evidence collection

1. Read source first and inspect canonical vs installed copies. Compare relevant file bytes/hashes and narrow diffs; do not treat unrelated local modifications as the cause.
2. Read auth JSON privately inside a script and output only allowlisted metadata: entry ordinal, priority, status, source kind, reset-presence boolean, and singleton-token-equality boolean. Never emit credential IDs/labels, tokens, decoded account claims, or raw errors.
3. Correlate logs by line number, timestamp and allowlisted event category; avoid dumping request bodies, channel identifiers or raw exception lines.
4. For strict read-only work, avoid calling live `resolve_runtime_provider`, `load_pool`, auth refresh/status paths without proving they are pure. Prefer source inspection and a synthetic harness.

## In-memory differential probe

Parse `gateway/run.py` with `ast.parse`, extract the actual `_rehydrate_session_model_override` and `_resolve_session_agent_runtime` methods, and compile them with postponed annotations in a minimal namespace. Do not import the application. Provide synthetic store/resolver/logging dependencies and simple fixture objects. Use `python3 -B` and write no script or fixture files.

Sequence:

1. Synthetic store returns model/provider/base_url only for an overridden channel.
2. Resolver initially returns credential A and pool object A.
3. Resolve overridden channel once.
4. Change synthetic resolver state to credential B and pool object B.
5. Resolve overridden channel again, then default channel.
6. Assert that the existing implementation returns A/pool A for the override and B/pool B for the default.

Call the method with `user_config=` because it is keyword-only. Supply any additional dependencies required by the current implementation. Report that this probe exercises actual method bodies with stubbed dependencies, NOT the full runtime or live provider.

The observed probe produced all four booleans true: override retained old token, override retained old pool, default used new token, and the two routes diverged. This demonstrates the defect mechanism; it does not prove the live gateway currently holds A. Current auth singleton may already match healthy B, so singleton-first resolution alone is not sufficient historical attribution.

## Minimal regression/fix proposal

Separate durable routing intent from ephemeral credentials. Resolve the chosen provider's current credential and pool at each external turn, retaining explicit model/endpoint intent. Refresh credential bindings without unnecessarily mutating frozen prompts/tool schemas. Check same-provider primary restoration rather than only cross-provider fallback.

Regression matrix:

- Hydrate override against A; then mark A exhausted and add healthy B in a temporary Hermes home. Both overridden and default routes must subsequently choose B.
- Saved official Codex URL must not unintentionally invoke the explicit-runtime pool-bypass path.
- Account header must correspond to the credential actually used, both at construction and rotation; use fake JWTs only.
- Stale same-provider pool must discover B during primary restoration.
- Genuine custom endpoint/explicit-key behavior must retain its intended isolation and not leak provider credentials.
- Credential refresh must not alter routing intent, session identity, frozen prompt or tool schemas.

Separate proposed fixes from implemented/tested ones. No production edits, auth resets, service restarts, or provider calls were performed in the investigation that established this mechanism.
