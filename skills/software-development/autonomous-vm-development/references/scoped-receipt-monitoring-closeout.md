# Scoped receipt-backed repair and monitoring closeout

## Trigger and approval communication

Use when an audit reports source/installed/receipt drift, an operator asks what approval is needed, or historical monitoring state must be reconciled without suppressing real findings.

John's explicit correction: **cut the noise; state the approval required.** Inspect the actual diff, recommend one direction, and say precisely what will change and whether restart, playback or deployment is involved. Example: “Approval to publish this documentation correction to source, verify the installed copy, and refresh its receipt. No playback or restart.” A clear affirmative approves that scope, including the stated publication and installation; it does not authorize unrelated fleet repairs. Final delivery should be a few lines: source PR, verification result, alert disposition, and exclusions.

## Unresolved issues and actionable approvals

For each unresolved issue presented, name its practical impact and concrete remedy. If permission is missing, end with an explicit request: “Approval needed: <project> — <specific change>; impact: <service/profile, deployment/restart/playback, or none>. Approve?” Do not substitute “needs reconciliation” or a bare list of findings for the actual decision. If the repair already has current scoped approval, label it authorized and state the remaining execution step or real blocker instead of asking for that approval again.

When John asks what remains, enumerate every known unresolved issue, including unchanged/not-due cases, and distinguish confirmed drift, provenance uncertainty and service outages. A resolved Music documentation incident does not mean other fleet issues are fixed. Notification cadence controls autonomous reminders, not the completeness of an explicit status answer. If a length/bullet cap would omit an issue or its approval request, shorten evidence boilerplate or group related actions; do not silently truncate the list. Keep detailed evidence in report files.

Never mark an incident resolved, drop it from state, reset its clock or suppress a genuine finding merely to shorten a message. Fewer words is a presentation change, not incident resolution or fleet-repair authorization. The read-only monitor presents decisions; only a separately authorized repair session executes them.

## Source-first documentation adoption

1. Inspect authoritative remote main, clean/dirty primary status, current installed diff, complete receipt scope, and project instructions. Decide whether installed content is legitimate work to publish or an unwanted change to restore. Never overwrite a beneficial installed correction merely to satisfy an old hash.
2. Use an isolated sibling worktree. Publish the smallest source change through the applicable PR/review/CI policy. Inspect actual manifest applicability for release bumps; do not infer it from the generic heading of a project policy. Verify reviewer assignment and returned PR metadata.
3. Run real checks. A dependency/setup failure is not a regression verdict: use a suitable existing complete test environment or establish the required environment, then rerun. Do not invent a passing result or remove integration coverage to make a documentation change green.
4. After the approved merge, fast-forward clean primary to authoritative main. Compare approved source blob, source disk and installed disk for **every** declared managed file. An already-identical installed copy needs no write; record equivalence, not a fictional installation.
5. Archive the original receipt before updating it. Refresh the managed-file expectations and authoritative-source metadata only after complete verification. Preserve historical loaded/build source identity and historical health/activation timestamps where no new runtime attestation occurred. A documentation-only merge does not prove a running process loaded new executable code.
6. Document current file-verification time separately from historical runtime observations. For changed source-equivalence metadata, recompute the full Git delta and prove executable files remain unchanged rather than copying an old classification.
7. Close only the exact incident covered by the new authorized receipt and complete evidence. Preserve unrelated records, source-change inventories, private mutable data and emission clocks. Retire the merged worktree/branch and verify clean main. No restart or speaker test is implied by documentation-only approval.

A successful example removed obsolete logger filenames from guidance while retaining the no-dual-write prohibition. All eight declared installed files were verified against approved source and the refreshed receipt. The installed guidance already matched, so there was no installed write, restart or playback. The reusable lesson is scoped source adoption and honest receipt refresh—not those particular filenames, commit IDs or incident counts.

## Receipt roots and semantic roles

- Resolve each declaration against its explicit role-specific root. A `managed_installed_sha256` map with relative keys refers to the declared installed root, not the Git checkout. Hashing source files can produce an entirely convincing but false installed-convergence result.
- Compare the complete resolved absolute-path set with the existing declared scope. Do not sample mismatches, shorten the scope or silently re-root paths. Protect private/unapproved paths; report their specific scope limitation without reading their contents.
- Separate deployed artifacts, recorded build inputs, current source, installed guidance, service identity and loaded runtime. New source differing from a verified older approved build is not automatically deployed-artifact corruption, nor permission to deploy latest main. Keep pending source changes visible in a role-qualified inventory.
- Verify every still-current declared mismatch is accounted for either as an actual current incident or as an independently proven source/build delta. An inventory entry's existence alone is not proof: validate its source revision, blob hash, current path/hash and receipt role.

## Stateful monitoring and delivery evidence

1. Archive original bytes and record hashes before reconciliation. Disposition every legacy record. Old observer limitations are historical uncertainty, not new incidents; absence from a budget-limited scan is not successful verification.
2. Keep stable incident identity separate from material fingerprint. Inspect the live state API and schema; **do not use a material fingerprint as the incident/state key**. Store normalized `state_key`, fingerprint, eligibility flag and reason consistently in current findings. `notification_due` is only the eligible subset; unresolved does not mean due.
3. Use canonical structured material and stable classifiers. Put explanations in presentation fields, not arbitrary fingerprinted prose. Timestamp, PID, ordering and other observations require boundary-specific semantics: incidental process information must not create artifact drift, but a required process-bound receipt mismatch remains a real control failure.
4. Save proposals at immutable per-run paths. A later scan must not overwrite the evidence needed to confirm an earlier delivery. Preserve failed or unconfirmed attempts. An initially eligible, never-emitted occurrence that becomes temporarily unobserved retains its first-eligibility provenance; restore eligibility only after fresh full-scope revalidation of the same identity/material. Do not manufacture first eligibility for ambiguous legacy records.
5. Proposal creation, scan completion, replay, file save and a bare scheduler success flag are not emission. Require a positively correlated completed non-silent output, exact response hash, same concrete job/target/origin, valid completion ordering, unchanged completion/target snapshots, and no delivery error. Inspect actual scheduler semantics before treating these signals as transport confirmation. Generated report timestamps are not authoritative completion times.
6. Acknowledge only matching incident fingerprints from that confirmed proposal; merge clock fields into current state without replacing newer observations or resolution evidence. A silent run never advances emission clocks. Closing an incident by verified repair is not an excuse to invent its delivery history.
7. Keep state, latest JSON/text, full version vectors, pending-source and preserved-work inventories aligned. If a pending envelope contains several incidents, retire only the repaired incident's entry with provenance; preserve remaining pending evidence and exact response association.

## Status-first answers and evidence-bound review

- Answer the user's operational question before changing configuration. Start with what was resolved and what is still open; then state the concrete approval needed. “Why so noisy?” calls for removing boilerplate, not muting findings or replacing a status answer with a notification-policy update.
- Label evidence freshness: a current read of saved monitoring state proves what is recorded, not that every recorded failure was freshly reproduced. Summarize only the relevant failing checks instead of dumping full vectors. Count distinct incidents separately from affected projects and identify which approvals already persist.
- Determine whether independent review is required or optional before dispatch. If required, keep the exact candidate and worktree available until the verdict arrives, validate its reviewed scope, and do not merge/install/retire first. Missing hosted checks do not waive an existing review requirement. Do not claim a pending or failed review passed.
- Verify reviewer requests through current PR metadata, not CLI exit status alone. If the requested reviewer is absent, inspect the review-request API response. Never claim assignment without confirmation, escalate collaborator permissions without approval, or invent an optional reviewer request as a mandatory merge gate.
- For a source-owned skill, compare the entrypoint and linked references together. A one-line entrypoint difference can conceal useful installed-only reference additions. Reconcile useful knowledge into source without discarding existing safeguards, then verify the complete installed scope and actual loader.

## Acceptance criteria and anti-patterns

- Test unchanged observations, genuinely changed material, actual successful delivery, failed/unconfirmed delivery and the reminder boundary separately. Keep the pre-run cadence baseline immutable.
- A pure-helper test suite can pass while the real cron hashes the wrong root, drops inventory fields, miskeys findings or never acknowledges delivery. Exercise the existing consumer and inspect its persisted artifacts and exact output.
- Do not repeatedly rerun a noisy whole-fleet cron to close a narrow documentation incident. Prefer bounded source/install/receipt proof and a scoped state transition when that is the approved task; never claim an unexecuted silent integration run.
- Strengthen a failing test's schema assumptions without weakening its proof requirement. Current source/build deltas belong in their verified inventory; installed mismatches belong in current findings. Do not replace blob/hash assertions with mere inventory membership, remove project/boundary checks, or rewrite acceptance expectations simply to get green.
- Repeated prompt expansion is not deterministic consumer repair. If live acceptance still fails, report the remaining failure honestly and fix within the authorized implementation scope; do not call the whole monitoring system complete after manually repairing one output file.
