# Garmin transport migration: verification before retiring maintenance

Use when comparing an official API with an existing Garmin CLI/MCP integration. Treat endpoint inventories as discovery evidence, not permanent guarantees; reread official documentation and current consumers.

## Separate the layers

Inventory each consumer, transport, credential/token store, scheduled job and service dependency independently. A successful MCP session watchdog does not prove a CLI using another token store is authenticated. Inspect actual source and active job definitions rather than assuming an old service remains canonical.

Distinguish:
- Authentication watchdog: probes credentials and may recover authentication.
- On-demand token renewal: performed inside an actual API request.
- Data ingestion: fetches and persists activities/health metrics.
- Device synchronization: uploads wearable data to Garmin Connect.

A keepalive does not inherently prefetch data, and successful authentication does not prove freshness. Removing authentication maintenance does not imply removing useful ingestion/coaching schedules.

## Official Personal API sources and contract discovery

- https://developer.garmin.com/gc-developer-program/personal/personal-api/
- https://developer.garmin.com/gc-developer-program/personal/personal-faq/
- https://developer.garmin.com/gc-developer-program/personal/swagger-docs/

If Swagger's HTML lacks endpoints, inspect its referenced page-component JavaScript. The page can embed the entire OpenAPI document in a JSON.parse string literal. Extract only that literal; never execute a downloaded bundle. A literal-only parser must handle JavaScript escaping before JSON parsing. Save the extracted spec locally and compare exact methods, paths, parameters and schemas programmatically.

At the investigated contract, a personal key was exchanged using POST `/personalapitoken-service/personal-api/personal-api-key/token` with `Authorization: ApiKey <key>` on `personal.connectapi.garmin.com`, without literal square brackets. The successful response was the bearer token itself as `text/plain`, not JSON. Forcing `Accept: application/json` produced HTTP 406 with a working key; omit that header or accept `*/*`. Do not conflate that request-negotiation defect with a separate credential rejection. Access tokens lasted 24 hours or until key expiry; renewed access was obtained with the key, not a refresh token. Verify the live contract before implementation. An on-demand token manager can avoid keepalive scheduling, but key rotation remains necessary.

## Read-only authentication probe

1. Discover the actual external env file without printing its contents. Print variable names/presence only; do not assume a user-supplied filename is exact.
2. Parse credentials in process using the project's supported env parser. Never put keys in command-line arguments, logs, reports or version control.
3. Use the documented scheme and endpoint. If authentication fails, retain HTTP status and a sanitized error body, not secret request headers.
4. One independent client check can distinguish a client-specific request issue from reproducible rejection. For curl, feed secret-bearing configuration through stdin rather than argv.
5. Treat a rejected exchange as an authentication blocker, not proof of missing health data or unsupported endpoints. Do not guess whether a key is expired, revoked or copied incorrectly without evidence.
6. A reproducible probe must persist failure metadata and exit nonzero on failed authentication. Do not let a later successful shell command mask its exit status.
7. Keep access tokens in memory for a disposable probe. If raw health responses are needed, save them privately, not in conversational output.

Do not persist a particular credential failure or env filename mismatch as a lasting environment rule.

### Active key shown, but the request is rejected

Treat this as an unresolved discrepancy, not a reason to repeat the same failing request or ask for a replacement key immediately.

1. Separate the evidence: an account screenshot can establish active status/expiry while hiding the secret. It neither proves nor disproves equality with the local saved credential. A rejected request does not identify whether the failure is credential identity, request construction, account eligibility or provider behavior.
2. Audit your own loading path first: canonical file selection, duplicate variable assignments, parser semantics, quote/comment handling, inherited-environment overrides and accidental encoding/formatting. Use the established dotenv parser, not ad hoc `split`/`strip` code as the authority. Compare values in-process with boolean-only output; never expose the values or unnecessary fragments.
3. Reconstruct the exact documented method, URL and Authorization scheme. Make hypotheses explicit and change one variable per bounded probe. If placeholder punctuation is ambiguous, verify it against the reference; a different error status is not proof of successful authentication. Preserve the sanitized response body and relevant challenge/redirect headers.
4. If a second HTTP client reproduces rejection, that rules out only some client-specific issues—not all request mistakes or provider-side causes. Inspect redirect handling and proxy involvement when evidence makes those relevant. Never disable security controls or use unrelated domains to test secrets.
5. Stop identical retries once reproducible. Report what is ruled out and what remains unknown. Ask John for only the smallest comparison that cannot be performed locally; do not casually transfer the whole diagnosis to him. Never request that he paste the key into chat.
6. Do not delete, rotate or regenerate an active key as an exploratory fix. Such a change can invalidate working consumers and requires explicit authorization plus a grounded reason.

Respond briefly when challenged: acknowledge the new evidence, identify the specific next diagnostic, execute it, and report its actual result. Avoid defensively repeating “I already tried it” or presenting another identical 401 as progress. If no root cause is established, say so; do not infer that the API or the user's key is defective.

## Consumer parity matrix

Read the real consumer workflow before declaring the API sufficient. Compare:
- Activity discovery, pagination, numeric IDs and local dates.
- Summary metrics and user/device feedback.
- Individual laps versus aggregate split summaries.
- Per-second timeline and timestamp semantics.
- Activity-zone durations versus user-profile zone definitions.
- Original FIT downloads and developer fields.
- Stryd versus Garmin power-source identity and validated primary-power selection.
- Completed workout steps versus planned calendar/adaptive workouts.
- Sleep, HRV, readiness and other coaching context.
- Any required write capabilities, such as workout creation/scheduling.

An endpoint absent from published OpenAPI is **not documented**, not a tested 404. A schema field is not proof that actual account responses populate it. An activity-associated workout endpoint is not automatically a planned-calendar replacement.

For per-second detail comparisons, match columns by each metric descriptor's key and metricsIndex before comparing values; Garmin can reorder descriptors between requests while preserving all telemetry. A raw array inequality is not evidence of changed measurements. Preserve developer/app identity and units separately when validating Stryd source attribution.

When evaluating a CLI transport seam, exercise the existing command handlers through an isolated explicitly injected Personal client and prohibit legacy login/fallback. Report required route/shape adaptations (e.g. profile and sleep), unsupported commands, and whether token reuse was only within one process. An in-memory cache test does not establish shared caching across independent CLI invocations.

FIT downloads may replace some missing telemetry endpoints, but require real decoding and comparisons. Never silently equate summary split arrays with all laps, profile HR zones with activity zone durations, or Garmin power with Stryd developer power.

### FIT-backed staging checks

- Decode downloaded archives in memory without extracting untrusted filenames. Validate archive size, selected FIT count, integrity and requested activity association before constructing the existing staging shape.
- Use actual lap messages, not aggregate split summaries. Check timer versus elapsed duration, meters versus centimeters/millimeters, and running cadence versus cycle cadence before mapping fields.
- Select session-level HR `time_in_zone` evidence by `reference_mesg`/`reference_index`; do not add lap-level and session-level totals together. Use actual recorded zone boundaries and keep unclassified time distinct rather than shifting zone numbering or inventing a boundary.
- Inspect `developer_data_id` and `field_description` metadata for developer identity. An empty result from a guessed decoder attribute is not proof that developer fields are absent. Keep native Garmin power and Stryd developer power separately attributable.
- Validate the decoded stage through the existing pure importer transformations before any isolated database integration. A decoder returning JSON is not proof that units, date, lap counts or source labeling match consumer expectations.

### Production authentication and process-boundary checks

When John explicitly orders complete retirement, treat that as replacement-and-decommission scope, not another optional-backend proposal. Preserve the existing command/staging contract and remove legacy browser/password/email-MFA fallback behavior. Keep verification and any existing GitHub approval requirements as concrete release gates; name the exact outstanding layer instead of repeatedly restating what the new backend “would not need.” Authorization to retire authentication does not authorize fabricated replacements for unavailable calendar/readiness data.

- Keep Personal API mode explicit and fail closed without legacy session/login fallback. Compatibility `auth login` may acquire a bearer token, but must not retain password/MFA behavior.
- Distinguish in-process reuse from cross-process caching. Verify ordinary independent CLI invocations against a separate private Personal API cache, with key-change invalidation, expiry handling, serialized acquisition, atomic writes and bounded authentication retry. Do not cache a key/token in reports.
- Prove the actual app-to-CLI env-file path or scoped environment injection. Repeat for installed compatibility wrappers; reading an env file only in the parent does not configure its child.
- Update stale executable auth guidance and service/MCP dependencies as part of the same release scope. Audit the root README and importer-specific README as well as skill entrypoints, linked references and compatibility scripts; fixing the primary skill alone can leave reachable browser/MCP recovery instructions active. Add source-guidance regression coverage for the actual reachable documents and test wrapper argv/env propagation. Preserve unrelated email accounts, health records and repositories; retirement is not permission for collateral deletion.

### Freeze before acceptance and review

For parallel implementation, use non-overlapping file ownership and agree the adapter/decoder contract before dispatch. Size each assignment to finish an executable vertical slice within the worker's tool budget; do not bundle token transport, every command mapping, FIT integration, dependency migration and documentation into one unbounded worker task. A worker reaching its iteration limit returns partial evidence, not completed implementation. Inspect the actual unfinished interfaces, retain RED/GREEN evidence and dispatch narrow completion work rather than restarting broad research or reporting success.

Freeze the complete candidate after workers finish, then run canonical tests and live CLI/consumer acceptance against recorded source hashes. A live probe while workers are still editing is provisional diagnosis, not a stable regression result or cutover gate; rerun after freeze. A passing AlphaRunner suite does not certify an unfinished CLI/FIT backend. Keep preliminary failures, final verification, independent review, published PRs, installation and retired operations distinct in reports.

## Cutover acceptance

Require evidence at each layer:
1. Cold-process authentication without existing unofficial session stores or fallback.
2. A known recent run plus a structured workout compared with existing canonical evidence.
3. Exact ID/local-date, summary, lap, timeline, zone and power-source parity, with explicit unresolved gaps.
4. Existing consumer/adapter behavior and isolated transactional import/read-back; no test writes to production health records.
5. Fresh-data retrieval after a real device-to-Connect sync.
6. Token renewal/expiry and cold-start behavior. A same-turn happy-path request cannot establish long-term stability.
7. Explicit retirement scope for each job/service once all its consumers have migrated. Leave working maintenance unchanged while verification is blocked.

Report documentation coverage, authentication success, data parity, consumer integration, freshness and long-term behavior as separate verdicts. Preserve a reproducible probe and compact result report instead of claiming an untested migration is complete.
