# Read-only parser and provenance review

Use for independent review of an implementer's changing worktree, particularly binary/archive decoders that expose JSON metrics.

## Snapshot and execution discipline

1. Honor the requested baseline literally: `git diff origin/main` includes tracked working-tree changes; `origin/main...HEAD` alone does not. Record baseline/HEAD IDs and `git status --short`; inventory relevant untracked tests separately. Do not fetch when network is prohibited.
2. Before reading, hash scoped files, including tests, docs and version manifests. Hash every file actually reviewed, marking full-file versus partial/diff-only inspection. Ideally read bytes and compute the hash together so evidence identifies the text actually inspected, not a later revision.
3. Compare hashes immediately before and after executing approved synthetic tests. A before/after match supports attribution but is not atomic snapshot isolation. If tests require a stable snapshot and changes are observed, stop further execution; do not repeatedly wait for the worker. Use an immutable copy only when the user's write scope permits it.
4. Disable bytecode/cache/report writes where possible (`python -B`, pytest cache disabled); inspect test setup first. Clear inherited service credentials in the child process without displaying them; use explicit synthetic transports. Network guards must cover the APIs under test and are defense in depth, not a complete OS sandbox. Disclose temporary fixture writes, and skip tests if the write prohibition includes those.
5. Report exact commands, interpreter/dependency versions, test count, skipped baseline and real exit status. A focused passing subset is not proof that the full baseline passed. A later source change invalidates final-snapshot certification even when earlier checks passed.
6. Return the requested JSON schema, actionable evidence and initial/final SHA256 maps. Distinguish reproduced bugs, inspected invariants, suggestions and unverified areas. Do not install dependencies, access secret stores, auto-fix, commit or publish as an implicit part of a read-only review.

## Adversarial decoder checklist

- **Time:** actual decoded UTC instants to Unix milliseconds; invalid/missing/array timestamps; avoid invented ticks, timezone shifts and sorting/decimation. Check what the decoder actually returns rather than assuming sentinel behavior.
- **Native provenance:** developer names or native-field hints must never create native metric columns. Do not infer sensor provenance from display names.
- **Developer provenance:** exercise duplicate/redeclared application indexes and field descriptions, including app ID removed or replaced, reused field numbers, and changed name/unit/scale/type. Verify both internal tuple identity and external descriptor-key uniqueness. A final descriptor must not retroactively relabel earlier observations. A UUID is declared metadata, not cryptographic device authentication.
- **Numeric shape:** verify finite scalar values before AND after scaling. Probe infinity, NaN and arrays separately; native and developer branches may differ. `json.dumps(value, allow_nan=False)` is a useful strict-JSON check; ordinary Python JSON serialization permits nonstandard Infinity/NaN.
- **Missingness:** missing power stays null/absent, genuine zero stays zero; no-record inputs must not invent samples from lap aggregates. Check sparse source columns and continuity without claiming coverage thresholds were enforced by the decoder.
- **Resources:** archive byte/member/decompressed-size caps do not bound decoded allocations. Look for record count × descriptor count dense expansion, repeated identity generations, duplicate definitions and output-cell limits. Demonstrate growth with small valid inputs; never run an OOM-sized reproduction.
- **Failure compatibility:** malformed ZIP, FIT CRC, sanitized errors and no cache-on-failure; shared download/cache; no legacy endpoint fallback; prior split/HR-zone contracts.

## FIT evidence from a reviewed implementation

These are probe patterns, not permanent claims about current repository code:

- fitdecode 0.11.0's reader registered developer name/base type/units/native-field metadata but not field-description scale/offset. A synthetic raw value 510 with scale 2 and offset 5 yielded 250 when the application applied the transform once. Reinspect installed dependency code before generalizing to another version.
- Native float32 +Infinity and developer float32 +Infinity survived one decoder into JSON; native uint16[2] became an array-valued power cell. In the same probes developer NaN became missing and developer arrays were skipped: do not report those as reproduced failures.
- Reusing developer index/field across two app IDs yielded separate internal columns with the same public key. Redefining the same app field changed the final descriptor name for earlier values. These are distinct from ordinary field-name spoofing, which the implementation correctly prevented.
- A small valid-CRC input with 80 application generations and one record per generation was 6,663 bytes but produced 80 × 81 metric cells. This establishes quadratic output structure without testing a dangerous payload.
