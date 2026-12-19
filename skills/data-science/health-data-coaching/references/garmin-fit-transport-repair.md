# Garmin FIT-backed transport diagnosis and repair

## Trigger and ownership

Use when authenticated activity summary/listing succeeds but a required detailed-telemetry operation fails, or when migrating an importer between Garmin API surfaces. This is engineering work; Sportscoach still owns coaching and the normal confirmed-task import. Preserve date, numeric activity ID, shoe, user testimony and genuine task authorization. A transport test does not authorize an import or rewrite task state.

## Diagnose the boundary, not just the status

1. Inspect the actual consumer call chain and the pinned executable's implementation. Distinguish summary `activities get`, record-series `activities details`, staging, and database persistence; similar command names are not endpoint parity.
2. With the existing protected env-file and token store, make bounded read-only probes for the same verified activity: summary, failing operation, supported original activity download. Never print secrets/profile bodies or replace credentials just because one route returns404.
3. If summary and original download work while the old details route fails, investigate capability/route incompatibility. Do not prescribe waiting for Garmin synchronization without evidence of delayed availability. A summary-only import would conceal missing evidence, not fix the dependency.
4. Check current official contracts and actual source. A README's historical “verified live” claim is not continuing capability evidence; correct stale reachable documentation with the repair. Do not assert that a route can never exist merely because one observed request failed.

## Prefer a compatible transport repair

Where the caller's schema remains useful, keep its existing command and normalized output shape, replacing the unsupported retrieval inside the transport. An authenticated ID-specific original FIT download can supply actual laps, zones and timestamped records. Reuse download/decode caches within a client; do not make detail failure optional or silently return empty data after auth/parser errors. Retain the consumer's independently checked summary ID and local date: FIT metadata does not independently prove Garmin's numeric activity ID.

For record-series compatibility, AlphaRunner consumes:

- `activityId`;
- `metricDescriptors` with explicit `key` and `metricsIndex`;
- `activityDetailMetrics`, each containing a descriptor-indexed `metrics` array.

Relevant keys are `directTimestamp` (UTC Unix milliseconds from actual timezone-aware FIT record timestamps) and `directPower` (native FIT record watts only). Developer power remains in separate columns carrying developer index, field number, original name, explicit unit and canonical application UUID where supplied. Never substitute lap averages for records or invent ticks, interpolated samples or missing watts. Preserve gaps, duplicates and input order; bounded rejection is preferable to silent decimation that distorts coverage.

## Source and serialization safeguards

- Inspect the pinned decoder's developer-field scaling behavior; apply FIT description scale/offset exactly once. Synthetic non-default scale/offset fixtures are stronger evidence than assumption.
- Require finite numeric scalar native and developer values, including scaled results. Infinity/NaN or arrays must not enter scalar power columns or corrupt strict JSON. Preserve valid observations when another field is unavailable; never convert invalid/missing values to zero.
- A developer field named Power does not prove native watts or Stryd. Keep unknown application identity unknown. For Stryd, preserve the consumer's exact application UUID/field-number, units, timestamp, continuity and coverage gates.
- A recorded Stryd descriptor—even many zero-valued records—does not establish positive valid power or that the physical pod was used. Keep the runner's “no Stryd” report separate from file metadata and investigate genuine conflicts rather than overriding testimony.
- Reject conflicting application/index or field-description redeclarations, or explicitly model immutable generations with unique public keys. Never retroactively relabel earlier observations with a later name, scale, unit or application.
- Keep archive byte/member/expanded-size limits and CRC validation. Also bound decoded record count, descriptor count and prospective dense output cells before allocation. Small FIT inputs can create quadratic rows-by-columns expansion. Late descriptors expand earlier rows too; a sparse-value count is not a dense-matrix bound.
- Keep limits explicit and documented. Test exact-limit acceptance and over-limit rejection with tiny patched constants, not huge/OOM fixtures.

## Verification ladder

Freeze the decoder and include untracked regression files before final independent review. Keep one writer per source file; an implementer, fixer and parent editing the same decoder while review runs creates unstable evidence. Use early reviews for findings only, then obtain a stable, hash-bound final verdict after fixes.

1. Reproduce the original consumer failure and create a deterministic RED test at the failing seam.
2. Use real synthetic FIT bytes through the real decoder: timestamp conversion, native/developer separation, explicit scaling, sparse/absent records, invalid values, conflicting metadata, CRC/ZIP failures and output expansion limits.
3. Exercise CLI → PersonalClient → mocked transport → actual parser, asserting the ID-specific download route, no old details call, shared fragments, safe auth failures and uncached parser failures.
4. Run existing downstream gateway/workout/environment tests without database mutations. Keep healthy staging/identity guards intact rather than bypassing them.
5. Build in a fresh locked environment, produce a wheel, install it into a separate verification environment and compare packaged module bytes with final reviewed source.
6. Run the actual consumer's read-only fetch and feature extraction through that installed package on the originally failing activity. Independently decode original record timestamps/native power and compare the entire returned sequence, not only sample counts. Verify missing/zero developer data does not become fabricated primary power.
7. Hash-bind the final independent review to the exact source/tests/docs/lock and package. Changes after review require revalidation. Keep synthetic tests/public PR text free of real activity IDs, health records and credentials; retain only necessary protected local proof and remove temporary raw/oracle data after verification.

Report separately: candidate implemented, package verified, PR reviewed/published, merge approved, pinned consumer activated, and run imported with verified read-back. A successful candidate or PR is not live activation, and neither is completed coaching. Honor the existing merge/activation approval boundary without re-confirming the already-authorized run's date/shoes.
