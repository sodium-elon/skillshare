# Source-owned specialist capability and protected learning

## Trigger

Use when a specialist repeatedly starts repository, package, configuration, scheduler or service work during ordinary domain requests, or edits installed knowledge outside its canonical release path. Missing capability and excessive capability are different diagnoses.

## Ownership and authority

- Identify the repository that owns domain doctrine, the repository that owns transport/voice guidance, the installed snapshots, profile configuration and service boundary separately.
- An intentional learning proposal is not accidental installed drift. Preserve its evidence and proposed wording before reconciliation; never delete it simply to restore matching hashes.
- Put reusable analysis rules in canonical domain skills/references. Keep persona in SOUL.md, transport in relay guidance, and personal measurements in the domain store.
- Separate an accepted recorded value, a proposed explanation and independently verified physical truth. A user's known recurring workflow can be a common explanation without proving that a particular event followed it. Once the user confirms the event's mechanism, do not keep calling that mechanism unknown.
- Manufacturer guidance supports hypotheses and method, not proof of an individual device's source configuration. Preserve source attribution and uncertainty; do not silently rewrite measurements or saved notes to make representations agree.

## Small source-owned capability contract

Prefer existing native configuration and filesystem controls over a new core framework.

1. Declare the profile's allowed toolsets, prohibited unrelated toolsets, hidden conflicting skills and required skill entrypoints in versioned source.
2. Inspect the actual inheritance path: base aliases, CLI, messaging platforms, API and Home Assistant can expose different effective schemas. If normalizing all existing platform entries, explicitly review that expanded scope.
3. Keep retrieval, calculations, domain commands, proposals, memory and authorized replies useful. Disable only unrelated surfaces. Tool removal is not a reason to remove legitimate specialist autonomy.
4. Apply structured changes through the supported profile-scoped configuration interface. A YAML editor callback should preserve unrelated settings and intentional restrictions, reject required-capability conflicts, back up original bytes privately, refuse an observed concurrent change, replace safely and verify readback. Never emit secret values in diagnostics.
5. Stage new skill writes for review. Source-owned installed doctrine still requires its source review/release path; approval of a staging record is not permission to overwrite protected canonical knowledge.
6. Where authorized, add a read-only startup verifier that rejects capability-policy drift and missing required entrypoints. Extend existing profile-scoped read-only mounts to all relevant owned knowledge, including transport guidance owned by another repository. Leave proposal/state locations writable.
7. Do not call this a hostile same-UID sandbox: retained shell/file tools and an operator outside the namespace have different authority. Explain the boundary honestly.

## Verification ladder

Use separate claims, not one broad 'verified' label:

- **Pure transformation:** preserve unknown fields and prior restrictions; test idempotence, invalid shapes, conflicts and platform inheritance.
- **Editor fixture:** temporary HOME/profile only; assert private original-byte backup, preservation, readback, idempotence and refusal to edit another profile.
- **Actual Hermes discovery:** isolate HOME/config/plugin discovery before imports. Check effective tool definitions and skill catalog, not just YAML. Verify required skills are visible, unrelated tools absent, conflicting skills hidden and a new skill write staged rather than installed.
- **Network isolation:** discovery/readiness checks may initialize optional providers or plugins. Block unintended network/model calls and scrub ambient credentials in fixtures; mark unavailable authenticated integrations as untested, not broken or proven available. Do not publish fixture artifacts externally.
- **Native startup:** an ephemeral unit starts with valid fixture configuration; policy drift, disabled write review and missing required knowledge prevent the main process from starting.
- **Native filesystem boundary:** open each real protected target for writable access *without truncation or writing*. Expect EROFS inside the proposed namespace; close unexpected successful opens and fail the probe. Verify a separate fixture proposal remains writable. Do not write real health records or trigger playback to test this boundary.
- **Owning-repository gates:** run each language's canonical tests after the last change. For an external-service failure, reproduce the exact failing test on unchanged source before calling it pre-existing. Report the full-suite failure and baseline evidence; do not turn a filtered pass into a claim that everything passed.
- **Activation:** source tested, independently reviewed, published, approved, installed, restarted, fresh tool schemas inspected and physical delivery observed are separate milestones. No fixture substitutes for a live/physical result.

## Restriction-preserving convergence and editor integration

Treat normalization as a migration, not permission to broaden existing selections:

- Inspect the installed native/MCP resolver before designing the contract. MCP server selections may be **bare names**, not only `mcp_*` names. Prefix-only rejection misses this case. When the intended policy opts out of automatic MCP discovery, preserve the resolver's opt-out sentinel and test it explicitly.
- Reject narrow or explicitly empty selections that conflict with required domain capabilities. Unknown extra names and explicit MCP selections require source-policy reconciliation rather than silent removal or expansion, even when accompanied by a broad legacy alias. Cover both base and platform-level selections.
- Enumerate approved legacy aliases and retired native extras in the source policy. Do not exempt arbitrary `hermes-*` prefixes. Current core bundles and obsolete template aliases are different evidence classes; document intentional migration of obsolete entries without claiming the runtime still defines them.
- Check required skills against both global `skills.disabled` and relevant `skills.platform_disabled`, validating map/list shapes. Correct files on disk do not prove a skill is discoverable.
- Before review, apply the pure transformation to the actual authorized configuration **read-only**, asserting input bytes remain unchanged and the result is idempotent. Synthetic happy paths can miss old default entries that prevent real convergence. Keep secrets out of output; this check does not authorize activation.

Inspect the installed CLI's editor invocation. If it executes `[editor, configfilename]` without shell splitting, `EDITOR` must be one executable pathname, not an interpreter/script/arguments string. Put arguments inside a quoted, executable wrapper and verify executable Git mode. Exercise the supported edit path in an isolated HOME/HERMES_HOME with a filename containing spaces. Use the actual CLI function or an AST-extracted trusted function with only external configuration boundaries mocked; direct callback tests alone miss wrapper/CLI integration. Keep execution of extracted trusted installed code confined to the test, not production policy logic.

Regression cases should include narrow/empty selections, preserved MCP opt-out, prefixed **and bare** explicit server names, approved/unknown legacy aliases, platform-hidden required skills with valid installed files, malformed values, input immutability, private backups, idempotence and wrapper argument validation. For native startup proof, assert rejected fixtures never execute the main process, not merely that the verifier returned nonzero.

## Review and release

Complete functional, integration and read-only current-configuration checks **before** freezing the candidate. Then:

1. Stage the exact owned paths, check unstaged differences and record the reviewed snapshot's diff hash or commit identity.
2. Dispatch one bounded independent review of that immutable snapshot. Do independent work in other scopes meanwhile; do not edit this candidate or repeatedly search/poll for background summaries.
3. Consume the completion verdict, verify its evidence, and consolidate blockers into a bounded fix pass. Re-run affected gates, freeze the final candidate, and obtain final review. If a late fix is necessary, invalidate earlier approval for the changed content; do not stack overlapping reviews of moving snapshots or claim an old verdict covers new lines.
4. Once the snapshot passes, proceed through authorized commit, push, PR creation and metadata read-back. Reserve time/tool budget for this handoff instead of spending it on repeated micro-audits and progress prose.
5. For multi-repository work, publish a clean independently reviewed repository immediately when authorized. Link companion work and state its unresolved blockers; do not withhold every PR because one repository remains blocked. Never publish an unsafe change as ready merely to provide a link.

A dispatched review is not a passed review. A local branch or pushed commit is not a PR. John's correction about missing PRs makes the deliverable explicit: provide the actual URL and verified reviewer assignment, not repeated 'final review is running' messages. When completion/blocker-only updates were requested, use that cadence. An unavoidable async boundary may remain pending, but distinguish the concrete gate from a promise and do not label the overall task complete.

Verify GitHub author and requested reviewer separately. For John's work the PR author is sodium-elon and requested reviewer/approver is johnroma; verify the actual review request after creation. A successful edit command alone does not prove assignment. If GitHub rejects the request, inspect collaborator permission and report the exact access gate; do not silently grant repository permissions or substitute the author as approver. Exact-head GitHub approval remains separate from scoped install/restart authorization.

Do not store transient HTTP failures, current PR IDs, pending review status, test counts or completed-work logs as doctrine. Keep those in PR evidence or session history.
