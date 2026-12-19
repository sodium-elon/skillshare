# Binary telemetry API compatibility: verified implementation pattern

Use when replacing an unsupported JSON API with downloaded binary telemetry while preserving an existing consumer contract. FIT-specific claims below were verified against fitdecode 0.11.0, not assumed for future versions.

Related umbrella verification guidance: [npm holds](read-only-registry-compatibility.md) and [prepared dependency review gates](prepared-dependency-review.md).

## Vertical test slices

1. Encode tiny valid binary files and run the real parser. For FIT, generate definition/data messages plus valid header/file CRCs and required session/lap fields. Do not mock the parser or hand-build its result as proof.
2. RED native timestamp + one measurement; GREEN minimal additive output. Explicitly extend old whole-result expectations while retaining every old split/zone assertion.
3. RED developer identity + units + scale/offset; GREEN separate developer descriptors. Add guards for spoofed native names/hints, unknown app, incorrect units, developer index redeclaration, missing fields, no-record files, and nonfinite numbers.
4. Exercise CLI handler → actual authenticated client → injected network transport → actual archive/parser. Assert the exact supported download URL and fail on unsupported legacy calls. Use synthetic credentials and temporary token/cache directories, never real auth state.
5. Prove successful fragments share one download/decode across consumers. Prove malformed/auth failures are not cached as successful empty data. Distinguish auth exit from general error; stdout stays empty on failure and stderr must not leak remote bodies or tracebacks.
6. Record exact RED/GREEN commands, counts, and causes. Passing-immediately guards document existing behavior, not a new RED cycle. A missing output key may produce an expected RED exception; distinguish it from broken fixture/import/collection errors.

## FIT source and unit pitfalls

- fitdecode 0.11.0 leaves developer values unscaled. Capture native `field_description` scale/offset and apply `raw / scale - offset` exactly once for the new telemetry output; verify nonidentity parameters. Recheck this behavior before using a different parser version.
- Native record power comes only from native fields, never developer names or `native_field_num` hints. Generate a separate developer key rather than copying an untrusted name into the native key namespace.
- Validate explicit watt units. Preserve developer data index, developer field number, and canonical hyphenated UUID derived from the application's actual 16 bytes. Unknown/missing applications stay unknown. Redeclaring an index without an app must clear prior app identity.
- Stryd attribution in the referenced consumer required application UUID `18fb2cf0-1a4b-430d-ad66-988c847421f4`, developer field 0, and continuous >=80% coverage. Preserve evidence; never infer Stryd from a name, native alias, arbitrary field number, or UUID embedded in a key. Threshold/source selection belongs to the consumer unless requested in the adapter.
- UTC milliseconds come from genuine record timestamps. Do not invent ticks, interpolate observations, or fabricate record power from lap averages. No-record FIT yields empty descriptors and samples.
- Missing values stay null in established columns, or lack a descriptor when the stream has no valid values. Keep genuine zero power. Preserve FIT order and gaps rather than hiding continuity failures with sorting/decimation.
- Filter nonfinite raw AND transformed developer numbers before registering a stream descriptor. Assert `json.dumps(output, allow_nan=False)` for NaN/±Infinity fixtures; permissive default serialization hides invalid data. Retain the native/timestamp observation when only its developer metric is invalid.
- Preserve byte/member/decompression bounds and sanitized archive/parser errors. An authenticated ID-specific download labels the requested activity; FIT alone does not independently prove Garmin's numeric activity ID.

## Isolated verification and concurrent edits

Use the user-specified interpreter with `PYTHONPATH` pointing to the candidate worktree. Check that the lock diff changes only intended project metadata; do not upgrade dependencies. If installation verification is authorized, set `UV_PROJECT_ENVIRONMENT` to a standalone temporary candidate before `uv sync --frozen`. Check lock consistency separately (`uv lock --check`); frozen sync does not resolve metadata consistency. Never sync the shared/production environment as a side effect of testing.

If a file gains sibling edits or a tool reports a stale read, stop writing, reread the current affected region, and reconcile a unique exact patch. Fuzzy matching can report success yet splice into the wrong nearby loop. Preserve sibling tests, check duplicate imports/unbound variables, then rerun the focused test AND full suite. Compute source hashes only after reconciled final GREEN. Report concurrent additions without claiming them as your own work.
