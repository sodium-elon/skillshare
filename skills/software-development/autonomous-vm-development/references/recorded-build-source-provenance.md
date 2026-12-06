# Recorded-build source provenance without activation

Use for a failing historical build receipt when emitted artifacts still match, especially when source_inputs_sha256 fails on instruction aliases such as CLAUDE.md.

## Authority boundary

Receipt/provenance repair is not release activation. When authorized only for provenance, do not build, install dependencies, restart services, read production environment files, invoke generation APIs, or deploy. Keep evidence in the named project workspace. Do not update global project-drift-state/latest files, cron, shared skills, or another repository under a project-only repair mandate. Explicit approval for the repair does not require repeated approval requests.

## Evidence-first workflow

1. Read the canonical receipt and repository instructions. Identify the recorded build commit, source map, artifact map, artifact symlinks, original observation times, and stated exclusions. Current HEAD is an observation, never a substitute for recorded build identity.
2. Archive exact original receipt bytes before amendment; record byte count and SHA-256. Do not JSON-round-trip the archival copy.
3. Resolve the recorded commit and tree locally using `git rev-parse <commit>^{commit}` and `<commit>^{tree}`. Inspect entries with `git ls-tree -rz <commit>`; use `git cat-file blob <oid>` for byte-exact contents. Do not rely on current checkout modes or `git show` output alone to interpret a symlink.
4. Reproduce the naive raw-blob comparison across every declared source path. Then test the actual receipt semantics. A mode 120000 blob contains link text, while a filesystem read during receipt creation may have followed that link and hashed target file bytes. Matching the recorded target bytes can establish dereferenced semantics without changing the historical hash.
5. Resolve relative links solely within the recorded tree, including symlinks in path components. Reject absolute paths, tree escapes, cycles, dangling entries, submodules, and unsupported terminal modes rather than falling back to disk/HEAD. Terminal modes 100644 and 100755 use blob bytes. Capture link path/mode/OID/text/hash, resolution chain, terminal path/mode/OID/hash, and expected hash.
6. Verify all declared source entries. Compare declared paths with recorded-tree paths and report differences explicitly; classify any intended exclusions instead of silently dropping them. Walk the complete emitted artifact root without following links: verify every declared regular-file hash, exact link map, missing/extra files, and unsupported entries. A subset matching does not prove complete inventory.
7. Collect only needed read-only runtime identity (PID, start time, cwd, argv, executable/unit hashes) when corroborating unchanged activation. Do not refresh historical HTTP/test observations unless actually rerun and authorized. Artifact proof is not process-memory or external dependency attestation.
8. If supported by complete proof, add typed provenance/observation metadata to the canonical receipt. Preserve original source hashes, artifact hashes, commit/version, build command, activation/build dates, scope, limits, and historical observations. Clearly type the addition as semantics clarification, not a rebuild. If artifacts genuinely differ, report the blocker; do not deploy to make the receipt true.
9. Re-run the same full verifier against the amended canonical receipt. Assert every pre-existing JSON field/value equals the archived original and only intended metadata fields were added. Verify original/current source and artifact results agree. Capture hashes of original receipt, amended canonical receipt, original/current proof, verifier, and closeout manifest; avoid circular proof/receipt hashes.
10. Exercise negative cases: wrong source hash, wrong artifact hash, shortened source scope, shortened artifact scope, and unsafe symlink resolution must fail. Persist test outcomes separately from successful proof.

## Monitor interpretation

Separate three findings: (a) raw link blob versus dereferenced-byte semantics, (b) actual source/artifact mismatch, and (c) newer-main release currency. The monitor must use explicit file-mode-aware semantics at the recorded commit and preserve full declared coverage. Closing a symlink false positive does not make an older build equal current HEAD. If monitor changes are outside scope, record the required interpretation change without altering its state/config or claiming the consumer is fixed.

## Verified example: Experiments

Recorded commit `92e1cf94e72965a65448b32d87ae94cd850e6c98`, tree `6fea355d76b3dd8388f6e7974d45d6aae8e6cc63`:

- CLAUDE.md: mode 120000, OID `47dc3e3d863cfb5727b87d785d09abf9743c0a72`, exact bytes `AGENTS.md`.
- Link-text SHA-256: `a54ff182c7e8acf56acfd6e4b9c3ff41e2c41a31c9b211b2deb9df75d9a478f9`.
- Target AGENTS.md: mode 100644, OID `0c55bd5c98982278c4d0ef240165eff9e796b8f4`; SHA-256 `a58055c7c94c0c88a0c3b5770c98d7a20b664b0413019da352d04bd20e025004`, equal to the original receipt's CLAUDE.md hash.
- Raw comparison: 49/50; commit-local dereferenced comparison: 50/50. Original/current artifacts: 34/34, no extra/missing files or symlinks. No source/artifact hashes replaced.
- Workspace evidence: `/home/john/projects/experiments.workspace/verification/recorded-source-provenance-20261205/` (`verify.py`, archived receipt, original/current proofs, closeout and negative tests). These are historical examples, not current-state assertions or a reason to hard-code counts into a reusable verifier.
