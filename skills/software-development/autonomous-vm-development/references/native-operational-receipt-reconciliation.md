# Native operational receipt repair and ownership revalidation

Use when an audit flags a native executable hash, stale PID binding, missing archived skill, or an old release receipt for an interpreted service. This is metadata reconciliation, not automatic package repair or restart authority.

## 1. Diagnose changed interpreter bytes before replacing anything

1. Reproduce the exact canonical receipt mismatch and validate every other declared path.
2. Resolve the unit's real executable and symlink chain. Identify its package with `dpkg-query -S <absolute-executable>` and installed version with `dpkg-query -W`.
3. Correlate package-manager upgrade logs with the change. A version string alone is not executable integrity proof.
4. Download the **exact installed package version** into scratch space using `apt-get download package=version`; extract with `dpkg-deb -x`. Do not install or downgrade it just to repair a receipt.
5. Establish the trust chain: verify the repository InRelease signature with the configured archive keyring; match the uncompressed Packages index hash/size to its signed SHA256 entry; match the downloaded package hash to its exact Packages stanza; compare the extracted executable with installed bytes. `/usr/lib/apt/apt-helper cat-file <Packages-index>` can decode the cached compressed index.
6. If the installed executable equals trusted package bytes and logs explain the upgrade, repair the stale receipt—not the working executable. Preserve the old expected hash, package version, observation date and receipt in history. If trust checks fail, stop metadata adoption and investigate integrity.

Scope the conclusion to the executable verified; this does not attest all interpreter libraries, dependencies or memory. Exercise the consumer's relevant behavior in an isolated test environment using that interpreter. Do not execute a recovery-capable validator merely for proof.

## 2. Canonical unit ownership wins over guessed project names

Read the receipt's declared unit, actual FragmentPath/DropInPaths, launcher and process chain. Confirm MainPID, `/proc/PID/cwd`, mapped executable SHA256 and disk device/inode equality. An inactive guessed alias is not an outage if the actual owning unit is healthy. Native vendor wrappers need no invented application Git commit.

For bounded scopes, invoke only the owned read-only probe functions after reading their implementation. A generic full validator may touch unrelated applications even in check-only mode. Distinguish TCP availability, HTTP reachability and real MCP protocol success; an HTTP 406 may be reachability evidence but is not a successful MCP exchange.

## 3. Prove equivalent releases without inventing a rebuild

For editable/interpreted services, compare the historical release revision, current authoritative main blobs, and disk bytes across the **complete applicable application/data/manifest/lock/launcher scope**. Compare path sets as well as hashes. Also enumerate live application/data files to catch untracked additions; explicitly exclude bytecode/cache scope rather than silently treating it as attested.

For any retained distribution, verify the entire declared emitted-file inventory and detect additions/removals. An isolated rebuild with the same complete output is additional equivalence evidence, not proof of when the existing output was built.

Bind a fresh harmless protocol probe to the actual endpoint/listener PID and editable installation owner. Keep Python package identity, independent JavaScript release identity and framework protocol-server version separate. A JavaScript package version does not identify a Python MCP daemon.

Refresh the canonical receipts atomically only after these checks. Preserve historical build date/revision in dedicated fields and the archived receipt; label the new observation **source equivalence, no rebuild/restart**. Do not imply heap or third-party dependency attestation.

## 4. Curator recovery evidence can outlive the original backup

For a missing skill, inspect the same-profile archive, usage `state`/`archived_at`, suppression entry and original curator run's `auto_transitions`. Original pre-run backups may have aged out. If so, inspect retained same-profile backups for the actual `.archive/<skill>/...` member and compare its bytes to the current archive. Keep historical recorded hash agreement as secondary corroboration.

Report separately:
- Original pre-run backup present/absent.
- Current archive bytes and retained-backup member hashes.
- Lifecycle metadata/transition corroboration.
- Functional capability not exercised, if applicable.

Do not claim a missing October backup was freshly revalidated because a November archived copy matches. Intact archived recovery bytes explain inventory change; they do not justify restoration, profile edits or inferred functional health.

## 5. Publication and report discipline

When source-owning existing guidance, give the reviewer exact primary **checkout file paths** and candidate paths. “Primary guidance” is ambiguous: a reviewer may instead compare against a central policy document. Require direct candidate-to-captured-primary byte comparison and link the central policy as the broader authority. Reproduce an apparent review defect before rewriting preserved guidance.

Separate publication safety, technical review, human approval and merge eligibility. A draft can honestly preserve a known release-automation blocker; technical approval must never be reported as clearing that blocker. Verify final reviewed hashes, remote head, requested reviewer, check runs and legacy statuses. Keep primary guidance bytes and unrelated staging unchanged until approved lossless integration.

Use a single writer or serialized aggregation for shared JSON reports; independent collectors should emit separate fragments, not race read-modify-write updates to the same report. Finish with a fresh full receipt readback and current PID/remote checks. Leave global audit/dedup/cron state untouched unless that scope was explicitly authorized.
