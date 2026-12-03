# Binary decoder contracts: synthetic bytes, provenance and offline parity

## Scope and acceptance first

For a file-allowlisted decoder worker, establish the parent-callable signature, consumer DTO field names/units, error contract and dependency owner before editing. Ownership of a decoder does not authorize client, CLI, manifest or lockfile changes. An instruction to work ONLY in a directory also constrains exploratory reads unless the user explicitly permits external source/fixture inspection. Ask for an in-scope contract or permission when needed; do not silently read another repository or private fixture.

Budget vertical tracer bullets and reserve final verification capacity. Patch each minimal GREEN coherently, not as many one-line tool calls. A full mapping of unrelated metrics is multiple behaviors, even when squeezed into one test. Do not start optional hardening while required offline parity remains unperformed.

## Real parser tests without private fixtures

Generate small synthetic FIT bytes in tests rather than committing real health exports. Exercise the actual parser loop with correct header, definitions, payload size and CRC. Keep all names, timestamps, positions and developer IDs synthetic. For little-endian FIT definitions the normal definition header is 0x40; developer definitions use 0x60 and an extra developer-field count followed by (field number, byte size, developer index). Use the library CRC utility rather than a separately invented checksum.

Verify synthetic definitions against the installed profile before treating failures as behavioral RED:
- FIT global message IDs observed with fitdecode 0.11.0: lap 19, session 18, time_in_zone 216, field_description 206, developer_data_id 207.
- Fractional running cadence fields used scale 128, not 256; combine integer and fractional strides/min before multiplying by two for steps/min.
- Use a normal modern synthetic FIT timestamp for UTC tests. Very early numeric values may remain integers rather than datetime values.
- Lap intensity numeric 4 decoded as recovery; numeric 2 as warmup. Verify enum mappings instead of guessing.

A wrong message number or expected scale is a fixture defect, not evidence the implementation lacks the requested behavior. Correct it, then obtain the relevant failing assertion before implementing. Missing-module errors establish scaffolding only. Never change expected values solely to match code; independently confirm the profile/units.

## Mapping and provenance

- Prefer non-null enhanced speeds; duplicate null fields must not erase valid values.
- Preserve timer versus elapsed versus moving duration distinctions.
- Convert only where the consumer requires it: mm to cm for step length/vertical oscillation, semicircles to degrees for coordinates, running strides/min to steps/min for cadence.
- Do not zero-fill absent measurements or fabricate required DTO fields. Define whether incomplete laps are rejected or accepted as partial before integration.
- Developer fields must not overwrite native fields even if their names collide. fitdecode field definitions expose `is_dev` and `dev_data_index`; capture developer application metadata explicitly.
- A name such as "Lap Power" with Watts is not proof of manufacturer or equivalence to native average power. Preserve actual field identity/value/units and application ID when available. A new `developerPower` namespace is a proposed extension, not automatically part of an existing consumer contract; obtain parent agreement or report the unresolved integration gap.
- Session time-in-zone and lap time-in-zone messages can coexist. Filter by reference message/index and define duplicate/multisession behavior rather than appending every array.
- Verify zone numbering, below-zone/overflow bins and bounds against the consumer's actual contract. In the completed Garmin consumer check, the legacy transform expected zones 1–5, while the real FIT contained bins 0–6: emit only 1–5 for THAT contract, retaining valid zero durations. The FIT-derived low boundaries used previous inclusive high + 1; saved activity-list data confirmed durations, not canonical API boundary values. Do not call boundary arithmetic full provider-boundary parity without an independent source.

### Offline parity recipe from the completed decoder work

Use an authorized existing real FIT read-only; keep portable tests synthetic. Decode raw bytes and an in-memory ZIP wrapper and assert identical DTOs. Compare lap count with session `num_laps`, summed lap distance/timer duration with both session totals and saved activity summary, and zones 1–5 durations with saved activity-list `hrTimeInZone_N`. Use explicit unit-appropriate tolerances (the observed check used 5 cm distance, 5 ms duration and 1 ms zone duration). Verify every lap's cadence against integer plus fractional FIT cadence, and check required measurements are present and finite. Count session/lap/zone/record messages as context, not a substitute for field parity.

The observed fixture had 23 laps, 44 time-in-zone messages and 3,319 records. Native average/max power were absent while developer `Lap Power` in Watts was present. Verify native DTO fields remain absent and developer identity/value/units remain available; do not infer equivalence or invent native enrichment. These fixture observations are not invariants for other activities.

Write only aggregate booleans/counts to an evidence report when its destination is explicitly authorized. A request allowing only source and test files does NOT implicitly authorize a persistent report elsewhere. Keep verification scripts in OS-safe temporary paths and remove them; never commit real health exports. Report portable tests, real-file parity, provider-boundary uncertainty and downstream enrichment needs separately.

## Archive and error tests

Use in-memory ZIP reads, never filesystem extraction. Cover exactly one FIT member, case-insensitive extension, corruption, truncated payload/footer, CRC mismatch, chained/trailing FIT payloads and ambiguous archives. Define unsafe-member behavior explicitly.

Resource-limit checks must bound archive bytes, selected-member declared size, actual decompressed bytes and relevant archive/member counts before expensive parsing. ZIP metadata alone is not the entire bound. If the public boundary sanitizes all exceptions, a mocked `open()` raising AssertionError can accidentally make a resource-limit test pass: assert the decompression method was NOT called, rather than relying only on the final ValueError.

Use a fixed sanitized public error, keeping private member names, field values and parser details out of user-facing diagnostics. Do not let broad error sanitization hide programming/test failures from verification.

## Required evidence and interrupted closeout

Report separately:
1. Behavioral RED and GREEN by slice, with actual runner exit status.
2. Final tests against the latest bytes, plus authorized regression gate and diff/file allowlist review.
3. Offline real-file parity: read-only aggregate counts and field comparisons, no copied raw fixture or private record dump. Message-count inspection is NOT decoder parity. Synthetic parser success is NOT canonical Garmin API parity.
4. Exact public contract, unit/provenance decisions, parent-owned dependency/integration steps, and unresolved gaps.

If interrupted after adding a test, say it was not run. An earlier six-test GREEN does not verify a later seventh test or unimplemented resource protection. Never claim live/offline parity when only metadata was inspected. Do not continue implementation or service operations when a later request is skill-library-only.
