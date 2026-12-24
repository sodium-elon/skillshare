# Dependency policy revalidation and bounded closeout

Use for isolated multi-repository dependency maintenance, especially after rejecting resolver-created exemptions or when a source-owned verifier sanitizes its subprocess environment. These are verification techniques, not permanent package/version restrictions.

## A fresh package store is not necessarily a fresh policy verdict

An observed pnpm run added a `minimumReleaseAgeExclude` entry during resolution. After the controller removed it, a subsequent install reported `Lockfile passes supply-chain policies (verified ... ago)` and exited zero—even with empty node_modules and a new package store. A new disposable HOME exposed the actual minimum-release-age violation. Package archives and policy-verification metadata have different cache lifetimes.

1. Capture the original manifest, lock, policy files and untracked-file inventory before resolution. Inspect tracked **and newly untracked** policy files after every install; pnpm can create an otherwise absent `pnpm-workspace.yaml` containing exemptions.
2. If resolution introduced an unintended exemption, remove only the owned change. Do not retain it because tests passed or because a frozen install reused a cached policy success.
3. For final policy proof after this repair, use empty node_modules, a separately empty store **and a newly created disposable HOME**, with no inherited XDG/cache directory pointing back to prior verification metadata. Set the declared manager's supported strict-policy CLI/config options explicitly. Do not delete shared caches or change project security policy.
4. Verify effective manager version, HOME/cache locations, store path and strict-policy settings. Inspect the installation log: a recent cached-verdict message is not independent revalidation of the corrected policy. Require the exact final lock to be checked under the corrected policy.
5. If the clean check rejects a young release, record publication time, configured cutoff and revisit condition. Select the highest supported mature release; archive the rejected lock externally and regenerate only the exclusively owned candidate's lock from its known-good baseline when necessary. Do not add exemptions, weaken peers or reset the primary checkout.
6. Rerun the same failing command, then all applicable gates, on the final supported snapshot. Reinspect policy files after each install and before review/publication.
7. Preserve earlier gate logs, hash maps, diffs and reviewer verdicts immutably. Mark positive results under the rejected/cached policy as **invalidated for final acceptance**, not as current passing evidence. Use new attempt labels and a new review artifact for changed source.

The observed case involved Hono 5.0.5 and a 24-hour policy; that version/date is historical evidence, not a standing hold. Query current registry metadata and policy every run.

## Environment-sanitizing verifiers need prerequisites in their own environment

A canonical verifier may invoke `env -i HOME="$HOME" PATH="$PATH" ...`, intentionally dropping outer `COREPACK_HOME`, store variables, synthetic credentials and output overrides. An outer install's success does not prove that the verifier resolves the same manager/store offline.

- Read the verifier's allowlist before running it. Preserve its isolation contract; do not broaden it merely to inherit convenience variables or secrets.
- Probe manager version and store configuration using the **same sanitized environment** inside the sandbox.
- Provision the exact declared package-manager distribution into that disposable HOME's default cache during a bounded network-enabled prerequisite step, then rerun the unchanged canonical verifier without egress. This is candidate verification tooling, not permission to change a shared installation.
- Where the declared manager supports it, a private HOME configuration file can retain the private store/script-suppression settings across `env -i`. Keep it outside source and production homes. Verify its effective value and installed `.modules.yaml`; do not assume configuration prefixes work identically across pnpm versions.
- A Git-hook launcher must carry the same strict-policy settings as installation/gates, not just the same store. Derive this from the candidate's actual verification configuration, not a hard-coded list of repository names.
- Keep failed prerequisite/hook attempts as historical evidence, repair the harness, and retry the exact canonical command. Do not call a cache miss or configuration mismatch an application incompatibility.

## Resolve a stale `latest` lock without weakening peers

ncu may correctly leave a dependency specified as `latest` unchanged while its lock resolution is stale. An updated companion package can then fail strict peers against that old resolution.

Trace the exact peer mismatch, query the current compatible release, and use the owning manager's supported in-range update command for the stale dependency. Inspect that manager/version's CLI options; some pnpm versions accept strict peers on `install` but require `--config.strict-peer-dependencies=true` on `update`. Preserve the existing manifest contract, regenerate the owner lock, and rerun strict resolution plus a fresh frozen install and full gates. Never change strict peers to false or pin an arbitrary older companion merely to hide the stale-lock issue.

## Keep source review and landing authority as separate dimensions

Record `source_review`, `required_remote_checks`, `push_effects_visibility`, `known_push_effects` and `activation_authority` separately. A reviewer can approve exact source hashes without establishing permission to activate a production integration. Conversely, an inaccessible hooks/settings endpoint is **UNKNOWN**, not proof of no automation and not proof that deployment exists. Investigate available repository-owned policy, workflows and deployment evidence; state the remaining uncertainty precisely instead of inventing a known deployment blocker. A known main-push publication/deployment integration needs its applicable separate authorization before landing. Do not impersonate an owner/admin, change persistent auth, disable integrations or overwrite an independent verdict to resolve the distinction.

## Reserve execution capacity for durable closeout

A large inventory plus repeated broad skill/API output can exhaust the tool-call budget before the final receipt is saved. Successful source pushes then outlive stale summaries.

- Build a reusable controller around compact per-project receipts. Save candidate path/branch, baseline, exact proposals/dispositions, staged hashes, gate command/exit/log digests, selected review and next executable step **as each phase finishes**; do not wait until fleet completion.
- Immediately after every merge/push, read back authoritative main, verify version/tree, reconcile the primary losslessly and atomically update the canonical/latest receipt. Keep immutable per-transaction receipts when a project lands multiple real changes in one run.
- Reserve a closeout tranche before starting another expensive candidate: canonical receipt status, remaining authorization questions, review states, unlanded work, lock ownership/release and cleanup eligibility. Limit initial reads to relevant sections and store large API bodies outside the compact receipt.
- Maintain a bounded single-run flock in a tracked controller. Release it in normal/error closeout (`finally`), not by hoping a helper's stdin stays open. Do not use stale PID-file locks; record process ownership and avoid killing an unrelated owner on resumption.
- If execution is interrupted, the receipt must already say **substantively INCOMPLETE** wherever final dispositions are missing. Preserve exact commands, outputs and reviewed/unreviewed scope. The next existing run verifies current remote state before resuming; it must not reconstruct landed candidates, repeat bumps or replay pushes.
- A later security-alert count change is not by itself a new dependency regression. Compare exact before/after package paths/versions and advisory identities; distinguish newly detected advisories, changed graph coverage and actual introduced packages. Never turn fewer alerts into a security-clean claim.
