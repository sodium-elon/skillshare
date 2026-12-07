# Prepare-only scoped monitoring closeout

Use for authorized convergence/monitoring bookkeeping when the user requests a dated proposal or closeout script, especially **DO NOT APPLY**. This is not a deployment workflow and not a new maintained scanner.

## Authority and discovery

1. Treat the allowed write directory as a capability boundary. Create only new dated artifacts there; do not modify global state/latest, repos, cron, services, profiles or skills during that task. A later explicit skill-maintenance request is separate authority. Never invoke `--apply` merely to test that it rejects missing evidence.
2. Inspect the ORIGINAL live state and latest reports before using saved snapshots or conversation claims. Concurrent monitor runs may already have resolved cases. Freeze byte-exact live originals and hashes; report any changed record population/status immediately. Preserve every already-resolved record exactly, including resolutions established since the task snapshot. Never reopen or overwrite it to reproduce an older expected transition list.
3. Read schemas compactly: keys, container types/counts, status/identity/boundary tuples and one representative row per role. Do not truncate a huge `json.dumps` or dump many entire records: full vectors/history quickly overwhelm context. Keep exhaustive rows in programmatic verification.
4. Discover canonical receipt paths, role roots, source maps, current exact identities and the monitor's history/supersession contract. Pin the absolute checkout identity for source incidents. Use read-only Git with optional locks disabled; query remote refs without fetch when fetch is prohibited.

## Resolution is not supersession

- A pure drift engine's unsupported success must remain unsupported. Do not change classifiers, synthesize supported observations, remove failed rows, or treat a newer receipt as proof that an old receipt passed.
- When explicitly authorized, record a trusted **exact-scope observer correction** or **source-publication resolution** with complete evidence outside the pure engine's success claim.
- A legitimate replacement release/receipt retires the contradictory OLD case into append-only `historical_superseded`, preserving its full original record, identity, material/fingerprints, original observations and all clocks. Attach the actual replacement receipt/revision, scope and required activation evidence. It is not historical success.
- If a case is already resolved in live state, freshly verify its scope but leave that record exact. New scoped evidence belongs in separate metadata/vectors.

## Complete evidence gates

- Require the actual final proof file. Missing proof is a blocker; never manufacture evidence to exercise a positive path. It is useful for default dry-run to verify the other scopes and save a clearly non-applyable proposal.
- Validate mandatory fields, types and strict truth flags. Index check rows by **(role/field, absolute path)**, not path alone. Require exact expected sets/hashes, no omissions/duplicates/extra roles and all expected/actual/status matches. Verify every supplied source AND artifact proof row, not just totals or selected rows.
- Respect the real schema: an empty discrepancy list is `[]`, an empty symlink map is `{}`; neither is an integer count. A saved process command line may be a shell-like string rather than argv; parse the declared representation before exact `/proc` comparison.
- For compiled receipts, verify immutable build inputs against the recorded Git tree. Resolve symlinks entirely within that tree, rejecting escapes, absolute links, cycles and missing/unsupported entries. Retain mode, object ID, link chain, resolved path and content hash. Separately observe current checkout bytes/new tracked files, rejecting symlink reads outside authorized roots.
- Verify exact artifact file/symlink inventory and bytes, not just entrypoints. Preserve recorded build/version identity and original receipt fields. Newer main is separate pending source, never evidence of deployment.
- For replacement runtime proof, recheck complete declared hashes, merged publication, current clean local/remote main, unit PID/invocation/start timestamp and process start ticks as applicable, executable/argv/cwd, PID-owned listener and native read-only health. Bind this to authentic controlled activation evidence; PID/cwd/disk/HTTP 200 alone do not prove a loaded release.
- For a web replacement, require all expected local/proxy/public HTTP roles and full canonical served-asset URL scope; freshly compare immutable asset bytes with declared artifact hashes. Dynamic HTML hashes are historical metadata, not necessarily immutable. Browser/database smoke may remain explicitly trusted parent proof if running it is out of this script's authority; do not claim independent execution.

## Lossless proposal construction

Deep-copy original state, then enforce narrow allowlists:

- Preserve unrelated complete role-qualified vectors, source/runtime observations, source inventory, preserved unfinished-work inventory, history and all emission clocks.
- Keep all source-only pending work visible. Replace old source inventory only with explicit authorized replacement provenance; archive its full old rows first. A scoped supplemental current-source inventory may coexist with the exact original global inventory.
- Archive retired pending envelopes with the entire original object, deterministic envelope hash, original proposal-file byte hash and full incident-key:fingerprint associations. Do not split or silently rewrite mixed envelopes that still include an unresolved case. No acknowledgment, delivery claim or clock advance.
- Preserve old `last_scan_at`, audit start/finish, coverage and global proposal timestamps. Add clearly named scoped closeout/observation timestamps instead of implying a fresh fleet audit.
- Derive latest JSON/text from ALL remaining findings, including `not_due`. Eligible lists contain only keyed findings and exactly match state's due-key list. Include pending source/work and explicit verification blockers; no scoped all-clear becomes a fleet-wide claim.

## Review, CAS and tests

Default to dry-run. Save unique immutable state/latest JSON/text proposals and a manifest first, including original global hashes, script/input hashes, output hashes, transitions, verified scopes and blockers. Write exclusive new files; never reuse shared proposal names.

If optional apply is requested for later parent use, require a prior **successful reviewed** manifest, verify its saved outputs and exact script/proof/receipt/policy hashes, freshly revalidate sources/receipts/processes, and compare ALL original global hashes immediately before writes. Do not silently rebaseline after a mismatch. Multiple per-file atomic renames are **not** an atomic transaction across reports: disclose this and require a non-overlapping monitor window without changing cron. Keep recovery originals/proposals; label apply success untested when actual proof is unavailable.

Test with real frozen baselines plus in-memory mutations (not fabricated production proof): missing/duplicate/corrupt/role-swapped expectations, omissions in every proof role, exact unrelated and already-resolved preservation, source-inventory replacement without authority, original superseded material/clocks, pending archive hashes/associations, not_due visibility/due-list alignment, and stale-hash CAS rejection. Run actual dry-run and record real exit/logs. Missing-proof exit 2 can be intentional: report it as blocked, not a failed positive test or success. Finally rehash live global files to prove preparation did not change them, and return script path/hash, tests/dry-run results, exact proposed transitions and blockers.
