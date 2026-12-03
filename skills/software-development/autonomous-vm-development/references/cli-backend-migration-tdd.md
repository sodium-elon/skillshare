# Bounded CLI backend migrations with vertical TDD

## Trigger
Replacing a CLI authentication/HTTP backend while preserving commands and JSON consumers, particularly with another worker owning a decoder or staging module.

## Workflow
1. Inventory the assigned worktree, ownership boundaries, existing tests and declared environment. Read referenced protocol evidence before designing routes or fixtures. A plausible endpoint mocked to return expected data is not protocol evidence.
2. Build a small acceptance matrix from the actual request: key/config selection, authentication, one real command path, cache lifecycle, errors, remaining command adapters, dependency retirement, documentation and regression gate. Distinguish required work from optional hardening. Do not invent additional requirements in the final blocker list.
3. Make the first tracer bullet exercise the existing CLI entry point through the new backend and an injected HTTP boundary. Prove its output envelope as well as its transport. A constructor-type assertion or missing-method exception is scaffolding evidence, not end-to-end completion.
4. Continue one behavioral RED→GREEN slice at a time. Apply the coherent minimal GREEN in one patch where practical; avoid spending separate calls on every import and line. Batch independent discovery reads, not sequential dependent TDD steps.
5. Reserve execution capacity for dependency/lock changes, help/docs, existing command and staging tests, final diff inspection and exact evidence. Reconcile remaining scope periodically rather than discovering all unfinished integration at the tool ceiling.
6. Integrate only against the coworker's agreed interface. Do not create placeholder coworker modules, change their tests, or edit protected staging code. Report an absent shared interface as a narrow integration dependency.
7. Run the authorized regression gate after the last edit. Report own new-test results separately from existing-command/staging regression results and live-service evidence.

## Credential-safe transport design and tests
- Bind credential-bearing requests to the documented HTTPS origin; reject absolute/network-relative URLs, traversal and embedded query fragments at the public path boundary before authenticating. Test the actual opener's redirect policy as well as injected transport behavior.
- Use `Request.get_method()` in urllib fixtures: a GET Request need not have a `.method` attribute. Repair a fixture error before claiming a behavioral RED.
- If the verified token endpoint returns plain text, exercise plain text without assuming a JSON wrapper or imposing an undocumented response negotiation header. Do not generalize one provider's token format or lifetime to others.
- Keep the new credential cache separate from legacy auth files. Exercise restrictive permissions, atomic replacement, credential identity binding, malformed cache recovery, expiry and rejected-token renewal. Locking code alone does not prove concurrency: use deterministic concurrent tests before claiming that guarantee.
- Bound 401 renewal; treat permission failures and transient/rate-limit errors explicitly. Do not replay unsafe mutations without a documented policy.
- Redact failures at the transport boundary, then expose a dedicated safe exception through the CLI. Verify `--verbose` cannot print raw URLs, headers, provider bodies, secrets or chained tracebacks. Avoid solving leakage with an indiscriminate catch-all that destroys all actionable diagnostics.
- Test legacy retirement at behavior and packaging boundaries: old credentials cannot trigger fallback, normal CLI import works without the old package, and manifest/lock/help/docs no longer advertise retired login/MFA. An AST import check alone is insufficient.

## Route and cache adaptation lessons
- Establish a route matrix from the current provider contract plus separately labelled live evidence: documented, live-but-undocumented, derived from exported data, or unsupported. A missing Swagger entry is not proof of live HTTP 404. Mock successes establish adapter behavior, not provider availability.
- Preserve only promised consumer envelopes. A direct provider DTO may need wrapping for an existing caller; report other changed shapes rather than claiming blanket MCP/API parity. Standalone workout-library operations are not interchangeable with activity-associated workouts.
- Unsupported commands should reject locally before credential lookup, file loading, or network requests; cover helper entry points too. Keep the old command inventory only if supported/unsupported status is explicit.
- When concurrent staging fragments derive from the same original export, share download and decode on the client under a per-client lock keyed by normalized activity identity. Test two concurrent consumers, asserting their fragment results and exactly one download/decode. Never let a mock omission during RED reach a live provider: inject a rejecting transport even when the expected path should be mocked.
- Validate malformed env-file handling and strict CLI date syntax before connecting. General ISO parsers may accept compact dates even when the declared CLI contract requires `YYYY-MM-DD`. Keep actionable locally constructed status errors separate from arbitrary exceptions and secret-bearing provider bodies.

### Garmin Personal API example (2026-10-25; recheck upstream before reuse)
Official contract: https://developer.garmin.com/gc-developer-program/personal/swagger-docs/

The Swagger page's script bundle embedded the route definitions. Extract script URLs from the page rather than persisting fingerprinted bundle filenames. Useful contract distinctions observed in this candidate:
- `/userprofile-service/userprofile/settings` replaces the old profile route.
- `/sleep-service/sleep/dailySleep?date=...` returns a direct DTO; the existing consumer used a `dailySleepDTO` wrapper.
- Daily summary takes `calendarDate` at `/usersummary-service/usersummary/daily`, without a display-name path component.
- HR-zone configuration uses `/biometric-service/heartRateZones/v2`; this is not activity time-in-zone data.
- Original FIT-derived activity splits/zones share a cache; `/details` had separate recorded live support despite absence from the retrieved Swagger.
- Read-only replacement dependencies and lockfile must retire password/MFA libraries as well as imports; generating/checking a lock is distinct from installing it.
These are dated integration observations, not a permanent exhaustive route allowlist or proof of canonical telemetry parity.

## Fresh ad-hoc verification and ownership blockers
1. Inspect full-suite imports before removing a helper. If tests outside the named allowlist still import it, notify the owning worker with the exact file/import and consumer seam; do not silently edit their tests or reintroduce retired authentication to manufacture green.
2. Execute the requested full discovery anyway and preserve the real failure output. Report an import-error placeholder separately from actually executed tests; `Ran 41` with one discovery error does not mean 41 behavioral assertions ran.
3. If an evidence notice requests a temporary verifier because no canonical gate was detected, allocate an OS-safe `/tmp/hermes-verify-*.py` using `tempfile.mkstemp` or `mktemp`. Explicitly write the script, then execute that exact path in a separate terminal call with the established interpreter, edited worktree and import path. Exercise current behavior, propagate child exit statuses, and clean only the allocated scratch path even on failure.
4. Label this **ad-hoc verification**, not full-suite green. Keep its fresh summary distinct from older full-discovery output and do not edit passing production code merely to satisfy a repeated evidence notice. A subsequent explicit rerun request still requires fresh execution.
5. For hash-bound delivery, calculate source/config/docs and saved test-log hashes after the last edit. Report exact commands, runner summaries and exits, plus the narrow outstanding ownership dependency. No-commit/install/deploy restrictions remain intact.

## Evidence and interruption
A narrow new-test suite passing proves those slices only. It does not prove CLI-wide compatibility, endpoint parity, clean-install dependency correctness or production readiness. If interrupted, list actual changed files, the last exact command/count/exit status, what was not run, and remaining requirements from the acceptance matrix. Do not promote inferred route fixes or possible features into established blockers. Preserve no-commit/no-deploy restrictions; a later skill-library request does not authorize continuing implementation.
