# Installed skill convergence without knowledge loss

## Trigger and scope

Use when a production audit reports source-owned skills differing from release main, especially where agents have extended installed guidance. Anchor to the user's current project and quoted report. This is source/install reconciliation, not permission to resume an earlier voice bug, replay an import, test speakers or restart unrelated gateways.

## Classification before mutation

For every managed file, compare current installed bytes with authoritative main, retained worktrees and the installer manifest:

- Equal to main: already converged.
- Different but equal to the recorded install: potentially an older managed snapshot; read the delta. Formatting-only changes still count as byte drift but are not behavioral defects.
- Different and not equal to the recorded install: local knowledge or code modification; preserve and inspect it rather than bypassing installer refusal.
- Installed-only reference: determine whether useful current guidance should become source-owned.
- Renamed historical SKILL snapshots: not automatically live entrypoints or current policy. Preserve/classify them; do not delete merely to make inventory reports green.

A stale receipt is a provenance gap, not proof that a running web artifact is wrong. Source-owned skill convergence does not resolve an unrelated application's build provenance.

## Source preservation and verification

1. Back up the scoped installed roots and manifest byte-for-byte outside the live skill tree. A targeted filesystem copy or archive avoids reconstructing redacted tool output.
2. Create a sibling worktree from verified release main. Copy only the useful installed guidance and necessary references; leave the primary clean on main.
3. Validate claims against current CLI/parser/schema and transport source. In particular, prompt instructions are not deterministic enforcement. Do not discard actual resolver IDs, unknown/no-match distinctions or current authorization provenance while summarizing results.
4. Run repository installer tests. Install to a fresh temporary skill root, then run verify there. Exercise actual Hermes skill discovery and linked-reference loading under an isolated HERMES_HOME; this is stronger than a handcrafted import or file-existence check.
5. Run relevant guidance-contract tests, lint/typecheck as appropriate, then publish the complete PR. Bind independent review to hashes of every changed/new file.
6. Read back PR head, requested reviewer and hosted CI. A CLI-returned URL alone does not establish reviewer assignment, review completion or readiness.

## Semantic reconciliation: newer is not automatically correct

Preserve useful installed knowledge, not every installed assertion verbatim. Trace each changed claim to the current parser, state machine, validator or command contract before adopting it. Examples:

- A generic confirmation error may also occur on a failed task that retains authorization. Read the actual import guard: if it requires confirmed status plus authorization, never document that a merely pending task can import. Preserve first-failure inspection, payload repair, current-scope authorization and transactional readback.
- An optional text field may accept omission but reject JSON null. Validate the actual filtering/type check and document omission rather than changing unrelated production validation to accommodate a bad generated payload.
- Runner banners are conditional output, not a universal first line. Preserve saved results, separate stderr, and remove only an identified banner. Never blindly discard the first line of valid JSON or repeat an expensive semantic/network operation just to repair projection formatting.

For guidance-only reconciliation, add one missing source-contract test, observe its assertion failure, patch that guidance, then run GREEN before the next slice. Label these as guidance-contract tests, not proof of changed runtime enforcement or live agent adherence. Retain existing permission, identity and scope safeguards.

## Pre-install inventory and manifest-only adoption

Do a fresh complete managed-file comparison immediately before installation, even when the earlier scan reported only a new reference. Include existing entrypoints, linked references and scripts; a new-file-only scan can miss older installed modifications. Capture source/installed/manifest hashes separately. A timestamp establishes a file's observed mtime, not when this reconciliation discovered it, who wrote it, or whether another agent is currently editing it. Correct any premature concurrency attribution explicitly.

If useful additional deltas appear:

1. Back up their raw bytes and the old manifest outside active discovery roots. Do not reconstruct files from line-numbered displays or redacted output.
2. Validate their claims against current contracts and preserve warranted knowledge in the sibling source candidate. Keep unrelated runtime operations and authorization windows unchanged.
3. Treat the expanded patch as a new review snapshot. Update the PR's scope/verification description, freeze every changed file and obtain the applicable full-scope review. Prior review remains historical; it cannot approve newly added files.
4. Give each new guidance behavior an assertion-level RED before copying the corresponding guidance. Runner/import/setup errors are not behavioral RED. Then run the canonical GREEN/typecheck/lint on the frozen candidate.

Inspect the installer before planning replacement. Some guarded installers permit normal upgrades from previously recorded hashes and also accept targets already identical to desired source. If ALL desired released-source files already equal installed bytes, normal `--install` may simply adopt their hashes into the manifest, including a formerly unowned reference. Use that path: no manual pre-copy, atomic replacement or guard override is needed. Confirm actual behavior from the installer, not an assumed generic contract.

After authorized merge, verify source main and the full source/installed/manifest vector. Distinguish a candidate's successful `--verify` from released-source ownership: a verifier may compare file bytes while ignoring stale manifest entries. Preserve the pre-adoption backup and state whether content changed or only manifest metadata changed. Fresh profile-loader readback remains a separate proof.

## Worktree dependency verification

Prefer the project's normal dependency provisioning. If deliberately using an already provisioned dependency tree in an isolated worktree, report that local checks use shared dependencies; hosted CI remains the portable verification.

With pnpm, automatic pre-script dependency validation may reject a symlinked node_modules even though the runner subsequently passes. Do not present that warning-bearing invocation as the clean final gate. For a known-good existing dependency tree, rerun the normal package script with the per-invocation setting:

```sh
pnpm --config.verifyDepsBeforeRun=false run test:run
pnpm --config.verifyDepsBeforeRun=false run lint
pnpm --config.verifyDepsBeforeRun=false run typecheck
```

This preserves scripts and lockfiles without changing persistent configuration. It is not a fix for missing or incompatible dependencies, and it must not conceal application/test errors. Hooks may invoke pnpm again without the setting; inspect their output and supply clean final verification separately.

## Release and installation

Keep preservation, publication, review, merge, installation and activation separate. A user's scoped reconciliation authorization is not a waiver of an independently required GitHub approval. Do not manufacture a policy gate when explicit promotion is authorized and no separate gate applies.

After the required approval and merge:

1. Prove released main includes the reviewed guidance and synchronize clean primary main.
2. Run the existing installer from that checkout. A refusal means reclassify actual local changes, not force an overwrite.
3. Verify all managed bytes/manifest and use the real consuming profile's loader. Preserve installed-only knowledge and backup snapshots deliberately.
4. Restart only an authorized consumer if its loading lifecycle requires it; recheck installed bytes afterward if shutdown hooks may edit skills.
5. Report packaging/load success separately from live agent adherence and physical Alexa answer capture. Historical successful confirmations or text replay cannot prove the user's current microphone answer arrived.

## Scoped delegated GitHub approval

When the user explicitly authorizes the agent to record approval, first inspect the PR author, authenticated identity, current head/checks and repository protections. GitHub does not permit an author to approve their own PR; that does not mean approval is unavailable when a separately authorized reviewer account is already authenticated.

Check available account credentials without printing tokens. Use a command-scoped override rather than switching global authentication:

```sh
GH_TOKEN="$(gh auth token --hostname github.com --user <authorized-reviewer>)" \
  gh api user --jq .login
GH_TOKEN="$(gh auth token --hostname github.com --user <authorized-reviewer>)" \
  gh pr review <PR> --repo <owner/repo> --approve --body '<accurate approval provenance>'
```

Read back reviews and confirm the expected reviewer, APPROVED state and exact reviewed commit. Do not disguise delegated approval as a human's independent review; state that it was recorded on the user's explicit instruction, separately from the independent technical review. Check the active account remains unchanged. Merge only when merge/release is also authorized and the repository's real gates are satisfied; bind merge to the verified head. Never bypass protections or treat this procedure as standing permission to use another account.

## Exact-head CI and safe intentional replacement

After pushing a correction, read `headRefOid` and the check/run `headSha`. An immediate `gh pr checks --watch` can return an old passing run before GitHub registers the new check. Query runs for the branch, identify the exact new-head run, and watch that run. After merge, check main's hosted run against the merge revision too.

An intentionally corrected installed document can legitimately differ from the previous install manifest. Handle that narrow case without weakening the installer:

1. Retain a verified byte-preserving backup outside the active roots.
2. Confirm released-main source matches the independently reviewed hash.
3. Confirm the current installed target matches the pre-change hash that was inspected and backed up. Abort on concurrent changes.
4. Stage a copy beside the target, hash it against reviewed release main, and atomically replace only that authorized target. Run normal install and verify across the authorized skill roots; do not globally disable divergence protection.
5. Compare every managed installed file with both source and the updated manifest. Compare all protected, non-target installed files with their pre-change backup hashes; verify the backup itself still matches. A successful installer message alone is not this proof.
6. Load entrypoints and references through the actual profile loader in a fresh process. For byte attestation, use the loader's non-preprocessed mode when supported and compare returned content with released source. Use the verified Hermes interpreter and an isolated HERMES_HOME first, then the authorized consumer profile after installation. Existing-session adherence and physical voice behavior remain separate claims.

After promotion, rerun canonical gates on clean release main and inspect any main-branch hosted run against the actual merge revision. Recheck live remote main, local HEAD, installed bytes and manifest together immediately before closeout. Remove temporary dependency links only after verifying their exact targets, and retire feature worktrees/refs only after clean-state and ancestry proof. Preserve backups. A skill-only change does not authorize an unrelated web rebuild or stamping a new source SHA onto older build receipts.

Classified historical `SKILL.profile-installed.md` snapshots can be archived outside active skill roots after validating their hashes; recheck archived bytes. Do not delete unknown references merely to silence an inventory warning.

## Local scratch lint versus source quality

A merged primary checkout can have clean Git status and green hosted CI while full local lint fails on Git-ignored one-off scripts. Inspect failing paths and `git check-ignore`; do not assume the merge introduced them. Run and report the full canonical gate honestly. If needed, run an explicitly narrowed source check such as `pnpm exec eslint . --max-warnings=0 --ignore-pattern 'tmp/**'` and label its exclusion. Do not call the full lint clean, persist an ignore/config change, or mutate uncertain scripts without authorization and datastore/task-completion evidence. Run typecheck separately so an earlier lint failure cannot conceal its status.

## Cleanup and handoff

Inspect closed/merged PR history and ancestry before calling retained worktrees unpublished candidates. For each removal, require a clean worktree and proof its head is included in authoritative main. Remove merged review/feature worktrees and proven-redundant refs, never the primary or a new pending candidate.

If a review/approval gate remains, provide the exact PR URL, CI/review status, clean-primary and cleanup results, and explicitly pending production installation. Continue outstanding work on a relevant review callback only if the current user task still authorizes it; a later skill-library request is not release permission.
