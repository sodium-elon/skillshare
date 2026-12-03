# Cross-platform provider recovery: evidence before repair

## Trigger
One chat platform reportedly stays on fallback while another uses the configured primary. Use alongside the authoritative Hermes skill/docs; this reference governs investigation and proof, not a particular installation's current credential state.

## Tight investigation loop
1. Ask for one minimal fresh message on the affected platform early. Observe a working control close in time. Do this before dispatching implementation based on historical errors.
2. Correlate ingress, session key/ID, effective model/provider, actual API-call completion or failure, fallback activation and final delivery. A model naming itself and pasted `/status` output are not sufficient proof.
3. Separate three events: initial primary request failure; restoration/retry on a later instruction; subsequent primary success or rejection. A restoration log followed by another rejection is not permanent fallback pinning.
4. Compare both platform routes: global configuration, channel/session overrides, rehydrated overrides, cached agent lifecycle, provider resolution and credential-pool selection. Examine cache invalidation and idle eviction before assuming an old runtime remained active.
5. Distinguish credential resolution from provider execution. A resolver returning a key proves selection, not that a model request succeeds.

## Secret-safe credential comparison
- Emit only the minimum necessary safe metadata: provider, entry label/short identifier, credential source, selection/exhaustion state and HTTP status. Avoid raw auth-store dumps, even recursively redacted ones: unusual field names and nested messages can leak identifiers or credential-management URLs.
- Compare token identity privately or with short one-way fingerprints when necessary. Never print tokens, refresh tokens, decoded account identifiers or full JWT claims.
- A read-only provider usage check must correspond to the credential/account under investigation. For OpenAI Codex, the inspected implementation uses `GET https://chatgpt.com/backend-api/wham/usage`, bearer auth and the relevant account header where available. Check current source/docs before reusing the endpoint. Report only status and necessary quota fields.
- A current token with available quota plus an invalid older token does NOT establish that an earlier failed request used the old token. Seek actual request-to-credential provenance.

## Hypotheses, not automatic fixes
A session model override may cache resolved credentials while default routing resolves them afresh. That is a testable hypothesis, not an incident conclusion. Reproduce it against the real runtime-construction seam with synthetic keys and network blocked. Preserve intentionally supplied custom credentials and model/provider/base-URL semantics. Trace cached-agent consumers as well as the resolver; fixing an unexercised helper is insufficient.

Do not delete credentials, reset exhaustion, change fallback policy or restart a gateway merely to turn a historical red log green. A genuine quota limit must not be bypassed by pretending the credential is healthy.

### Recurrence acceptance matrix
When prevention is explicitly requested, keep that deliverable open after a successful smoke check. Reproduce the lifecycle defect independently of the transient incident:

1. Select or rehydrate a managed route using synthetic credential A and pool A.
2. Rotate temporary auth storage to healthy credential B/pool B, with A unavailable.
3. Resolve the affected override and the default control again. Both must use current managed credentials without changing the selected route; verify downstream account headers/client identity where applicable.
4. Exercise cached-agent reuse/invalidation, not just a standalone resolver. A fresh token must reach the actual consumer.
5. Inspect primary restoration with a stale **same-provider** pool: checking only provider mismatch can leave old inventory attached. Test this path separately before claiming the whole restoration class is repaired.
6. Verify typed selection, picker selection, persisted rehydration, explicit custom-key preservation, and initial credential-resolution failure recovery. Refresh token/pool as a coherent pair; do not let refresh failure silently reuse a known-bad snapshot or overwrite an explicit endpoint's ownership.

Use real imported consumers with network rejected and temporary auth/session stores. An AST harness can expose the defect quickly, but does not alone prove integrated runtime correctness. Keep source reproduction, historical incident attribution and post-install live proof separate.

## Outcome and closeout
- Fresh affected-platform success without intervention is **verified recovery**, not an implemented fix.
- Historical rejection plus later success leaves the reason for the change unresolved unless additional evidence identifies it.
- Keep incident availability, recurrence investigation, tested candidate, released source and live deployment as distinct states.
- A passed smoke check does not complete an outstanding delegated investigation. A cancelled plan item does not itself cancel a running worker. Keep the handoff honest; review pending results only within the user's current scope.
- When the user switches to skill-only maintenance, do not resume source edits, publication, installation or service control on a worker callback.

## Reporting shape
State: affected-platform request/time; actual successful or failed provider calls; what changed (including nothing); what remains unproven. Correct an earlier overconfident diagnosis directly rather than defending it with stale evidence.
