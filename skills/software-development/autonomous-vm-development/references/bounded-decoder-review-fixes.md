# Bounded decoder fixes and stable review evidence

Use for focused fixes to parsers that accumulate sparse records and later materialize dense public output, especially in an already-dirty shared candidate worktree.

Related guidance: [binary telemetry contract testing](binary-telemetry-contract-testing.md) and [read-only parser review](read-only-parser-review.md). Audit delivery stays concise JSON plus separate evidence. For read-only reviews, do not poll a changing implementer snapshot; flag changes instead of certifying mixed evidence.

## Review-fix workflow

1. Read the actual independent report and inspect current source/tests before fixing. Establish a file allowlist; distinguish pre-existing modifications from your edits. Permission to change one new test expectation does not authorize weakening baseline tests.
2. Reproduce each issue with tiny, valid synthetic input through the real decoder. For binary formats, regenerate valid checksums so failures test semantics rather than corrupt input. Observe RED before changing production code. Preserve passing controls alongside rejection cases.
3. Keep provenance immutable: a declared source index must not switch application identity (including known-to-missing or missing-to-known), and a field identity must not acquire different name, scale, offset, units, base type, or native-field hints. Reject conflicting declarations with the public sanitized error; permit identical repeated metadata. Compare full decoded field-description metadata, not only the displayed name. Native and developer sources must remain separate.
4. Bound the output shape, not just compressed/decompressed input bytes. Track retained records and actual observed columns incrementally. Before appending a new row, compute prospective dense cells as `(len(records) + 1) * current_columns`, including columns first seen in that row. A new column adds missing cells to every earlier row. Check record, descriptor, and cell caps before dense allocation; reject excess rather than truncate, interpolate, or decimate.
5. Count actual emitted columns: timestamps count; native power counts only when a finite scalar has actually been observed. Unused developer declarations, missing values, arrays, and nonfinite observations must not create columns. Preserve finite guards on raw and scaled values.
6. Test tiny patched caps, equality-at-cap success, and just-over-cap failure. Include fixed-column row growth, late native power, late developer columns, multiple new columns in one record, identical redeclarations, and conflicting redeclarations. A wrapper around the real reader can count consumed data messages and prove early termination before a trailing record without large/OOM fixtures.
7. Complete with a hash-guarded final snapshot: hash core sources, all tests, docs, and manifests before running focused tests, the entire suite, diff whitespace checks, and any authorized offline lock checks. Hash again afterward and reject a mixed snapshot. Persist exact commands, exit codes, stdout/stderr, TDD observations, and before/after hashes in the requested machine-readable artifact. Validate that artifact and recheck hashes before declaring completion.

## Concrete FIT case (reference, not universal policy)

The Garmin FIT details review used caps of 200,000 retained timestamped records, 64 actual native-plus-developer columns, and 2,000,000 dense cells. Public rejection was `ValueError('Invalid activity FIT archive')` with exception context suppressed. Small valid-CRC in-memory FIT fixtures exercised the real fitdecode reader; no live API or production data was necessary. The final focused regressions were 10 tests within a 73-test suite. These counts describe that snapshot, not future expected suite sizes.

## Delivery discipline

Use user-provided existing interpreter/tool paths when available; these are session inputs, not permanent tool locations. Do not install source, bump dependencies/version, commit, push, or write profiles during a review-only fix unless separately authorized. Explain results concisely: fixed issues, allowed files changed, actual test/check results, blockers, artifact location, and core hash. If checks failed, report the real failure rather than substituting plausible output.
