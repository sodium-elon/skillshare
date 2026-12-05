---
name: autonomous-vm-development
description: "Autonomous VM engineering for John: Git, web apps, MCP, testing, and verified delivery."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [autonomous-engineering, vm, frontend, nextjs, tanstack-start, mcp, git]
    related_skills: [github-repo-management, github-pr-workflow, test-driven-development, systematic-debugging, requesting-code-review]
---

# Autonomous VM Development

## Approval and receipt closeout

John's “cut the noise / what approval?” means: name the concrete action, scope and restart/playback/deployment impact; skip hashes and audit recaps. Inspect the diff before recommending source adoption versus restoration. “You got it” authorizes that stated scope through tested publication, installation/equivalence and receipt refresh; no repeated approval request. Close only the proven incident, then report the PR link, result and exclusions briefly. Prompt edits or unit tests alone do not prove the actual monitoring consumer is fixed. [Procedure and pitfalls](references/scoped-receipt-monitoring-closeout.md).

## Unresolved issues and approvals

Brevity must never hide unresolved issues. For every unresolved issue presented, state the concrete remedy and exact approval required, including affected project/service/profile and restart, playback or deployment impact. End with a direct approval request when permission is missing; a list of problems is not an approval request. Already-approved work must be labeled authorized, with the remaining action or blocker; do not request the same approval again. When asked for status, list every known unresolved issue regardless of notification cadence. Never confuse “not due for another notification” with “resolved.” Keep alerts concise by removing audit boilerplate, not by omitting outstanding issues. [Reporting contract](references/scoped-receipt-monitoring-closeout.md#unresolved-issues-and-actionable-approvals).

## Overview

[Drift/seam TDD/closeout](references/stateful-detector-root-cause-audits.md). [Repair, not alert muting](references/approval-aware-fleet-repair.md).

Read-only: no writes. Approved repair: no reapproval; honor gates. Outages first. [Review](references/hash-bound-independent-review.md), [closeout](references/dependency-maintenance-closeout-contracts.md), [source-policy/releases](references/source-policy-release-reconciliation.md).

John's PR-free dependency exception includes necessary authorized migrations and instruction repairs, not unrelated changes, protection bypasses or deployment. Drift stays read-only. See [fleet policy](references/workspace-dependency-maintenance.md) and [review/bot evidence](references/dependency-maintenance-review-and-bot-evidence.md).

For John's explicitly authorized patch/minor Dependabot batches, the applicable app PATCH bump may follow the merged batch; finish it before closeout, and tell reviewers this exception rather than inventing an older same-PR-version blocker. Never auto-merge majors or your own PR commits. Validate against current main, bind independent review to exact changed-file hashes, and verify landed squash-tree parity. Generated bot workflows are not application CI; accepted rebase requests are not green CI. No-activation audits must distinguish continuous services from independently triggered periodic oneshots without hiding observed deltas. See [exact bot merges and runtime guards](references/dependency-maintenance-merge-tree-and-runtime-guards.md).

Current environment details can change; see `references/palladium-architecture.md` for the architecture snapshot captured from John.

For John's durable coding-expert setup — `coder` as orchestrator, specialist coding profiles, project memory folders, Kanban handoffs, and shared databases that coding agents may inspect — see `references/project-memory-and-expert-profiles.md`.

## When to Use

Use for verified VM engineering: Git worktrees, Next.js/TanStack apps, MCP, implementation, review and real gates—not pure research. Use GitHub skills for GitHub-only work and `hermes-agent` for Hermes internals.

Maintenance: preflight protections before expensive preparation; keep baselines outside test discovery; verify symlink modes and guidance bytes; preserve distinct immutable reviewer artifacts; resume failed closeout without replaying successful pushes. Verify `pnpm_config_store_dir`, script suppression and `verifyDepsBeforeRun=error` for nested commands. See [harness integrity](references/dependency-maintenance-harness-integrity.md).

## Operating Contract

1. Start from the live repo or filesystem state. Do not assume project layout.
2. Prefer action over explanation. If a command, file read, or test would improve certainty, run it.
3. Make minimal, targeted changes unless John asks for a rewrite.
4. Verify with the project’s own tools: tests, typecheck, lint, build, dev-server smoke test, or MCP probe.
5. Report what actually ran and what it returned. No fabricated outputs. No “should work” theater.
6. If blocked by credentials, missing services, unavailable ports, or host-only resources, state the blocker plainly and offer the narrowest next step.
7. When John explicitly asks for a verified change to be committed and pushed to `main`, do not stop at a local commit. First audit every commit ahead of `origin/main` (a push may include older local work), rerun the final verification gate, commit the requested change, push `main`, then prove the remote branch SHA matches local HEAD and inspect any CI runs. Never infer permission to merge, deploy, or push unrelated history from a generic request.

## Release Closeout

“Finalize” means current authorized execution: no generic reapproval or stale inferred gates; honor enforced checks. Use only authorized canonical activation; probe the homepage before success receipts. See [production verification](references/production-optional-import-release-verification.md), [provenance](references/provenance-release-closeout.md).

## Bounded Verification and Review Handoff

Keep verification proportional to John's requested change. Run the canonical gate
in the exact edited worktree with the established interpreter first; accidentally
running tests from a different dirty worktree is not baseline evidence. Preserve
unrelated edits using an isolated branch/worktree from the verified remote when
appropriate, rather than restoring or staging another worker's changes.

Before every commit, keep the patch KISS/DRY and match the surrounding style.
For creative UI/visual work, defer tests/linters until John likes the result or
commit is imminent; do not apply that exception to backend bug fixes.

A fresh optional interpreter/environment is a separate experiment. If it fails,
compare the unchanged baseline in that SAME environment and compare failed test
identities—not just counts—before calling it a regression. Do not turn an already
passing narrow fix into unrelated dependency/manifest repair without need. Avoid
optional installs that add approval gates to an otherwise verified commit/push.
Keep scratch environments outside the repo; inspect and remove only newly
generated untracked lockfiles, never the project's canonical lockfile.

Pre-publication verification must distinguish portable clean-checkout/CI checks from tests that require an installed host checkout. Host integration passing locally does not prove the declared repository CI recipe passes. Provision/document the host fixture or use an explicitly separated integration gate; never hide required coverage with silent skips. When tests import `hermes_cli` (or other Hermes Agent modules), use `pytest.skip(allow_module_level=True)` or `pytest.importorskip()` to skip cleanly in CI — see `references/hermes-host-integration-test-ci-skips.md` for the two patterns, verification steps, and common pitfalls. Check live CI after publishing, report pending/failing checks, and distinguish GitHub's ready-for-review flag from merge-ready. Keep the complete PR handoff prompt rather than withholding all publication until unrelated verification work is finished.

Before freezing for review, stage only the intended candidate files and run
`git diff --cached --check`; an unstaged diff check misses initially untracked
files, including trailing-blank-line failures. Complete formatting first so a
cosmetic cleanup does not needlessly invalidate the approved hash snapshot.
Fail-stop publication: chain hash guards, checks, commit and push with `&&`;
a newline after a failed Python heredoc does not stop Git. Hash mismatch blocks
publication. Verify remote SHA. See [packed-runtime gates](references/packed-runtime-release-gates.md).

Freeze source and the complete changed/new-file set throughout broad gates and
independent review. Require parseable approval, no blocking findings and exact
reviewed SHA256 parity; refresh review after changes. Keep tested, reviewed,
committed, pushed and deployed distinct. Do useful final verification while
review proceeds, not duplicate reviews or incidental work merely to wait.
See [frozen-source review and gate handoff](references/frozen-source-review-handoff.md)
for full staged/unstaged review, mixed-source test, fixture and artifact rules.

For repeated automated "unverified" notices, run one fresh direct, unpiped
canonical test command and report its actual exit status. Record the deterministic
code gate separately from an external-service live probe: a chained network
failure must not obscure which tests/typechecks passed. A bounded live retry can
confirm a transient failure, but report both attempts and the latest real timing;
never turn one fast run into a latency guarantee. Passing offline tests does not
prove current external availability. A duplicate notice without code changes is
not a new failure. If no canonical gate is detected and the verification notice
requests an ad-hoc script, create one with `tempfile.mkstemp` under `/tmp` using
the `hermes-verify-` prefix, exercise current changed behavior, propagate failed
assertions/nonzero child exits, and remove the exact scratch path in `finally`.
Label this ad-hoc verification rather than repository-suite green. Prefer one bounded create → execute → cleanup lifecycle for the scratch harness, with `tempfile.mkstemp`, argument-array subprocess execution and exact-path removal in `finally`; do not leave a newly written verifier as another unverified deliverable. Avoid nested shell quotes around multiline Python containing the same quote character. Syntax-checking helper artifacts and rereading saved live reports must be labelled separately from freshly exercising changed behavior. See `references/release-progress-and-wheel-isolation.md` for scratch-harness and concurrent-release closeout pitfalls. A script that
only rereads an earlier passing report is not fresh parity evidence: recompute
any comparisons being claimed. Keep previous passing evidence distinct from a
new attempt pending approval; do not bypass an approval gate or imply it ran. Do not repeatedly modify passing code or assert a tracker root
cause without evidence. An explicit new instruction to rerun tests requires a
fresh execution within the authorized scope, even when the notice is duplicated;
never copy the previous passing summary as if it were new tool evidence. This
does not reopen implementation or release scope.

A zero exit status with green assertions is not a clean verification run if the
runner also emits module startup errors or hangs at shutdown. For backend Vitest
suites that accidentally boot application-server plugins, use config isolation to
confirm the cause, then—within authorized scope—provide a minimal dedicated test
config and rerun the standard package command without bypass flags. Keep the fix
KISS: do not alter working application build configuration or add a framework
just to quiet unit-test startup. Do not rerun committed data mutations to satisfy
an evidence tracker; independently read back the store instead. Isolate fixture
credential fallbacks so failed assertions cannot print production secrets.
See `references/canonical-verification-and-safe-repairs.md` for the diagnostic
recipe, transaction/read-back safeguards, and credential-safe fixture practice.

Respect denied commands exactly; never retry via a rephrased command or alternate
route. Determine the denial's scope from the actual user/tool response. If it
explicitly pauses the workflow or further side effects, stop those operations
and request narrowly scoped renewed approval. A clarification timeout is not
consent, and a later verification-only request is not commit/push authorization.
Do not convert a scoped denial into a permanent global capability restriction.

## Native Runtime Integrity and Exact-Path Recovery

See [receipt repair](references/native-operational-receipt-reconciliation.md).

For a recurring agent/tool failure, correlate the current request with the actual
failing command before reusing an earlier model, transport or gateway diagnosis.
A successful model reply or healthy service does not verify a downstream analysis,
import or native executable. John's requested persistent fix needs evidence at the
failed operation, not another adjacent smoke test.

When a command dies by native signal without a language traceback, isolate parent
versus child, capture a small read-only fixture, and minimize the failure outside
the application. Check executable integrity against the trusted distribution for
the SAME version before upgrading, pinning a new runtime, changing application
code or blaming CPU features. A working alternative version alone does not prove
a version defect. If verified same-version bytes fix the reproduction, repair the
installation within authorized scope rather than inventing a source-code change
or unnecessary release. Shared executable repairs affect future consumers across
projects; identify that scope and preserve existing approval boundaries.

Verify the exact failed command with the consumer's relevant environment without
printing secrets, then run the project regression gate and recheck installed bytes.
An on-disk atomic repair persists across new processes; already-running processes
may retain the old mapped executable. Report that distinction, read-only versus
completed mutations, and unknown corruption origin. Do not promise recurrence
prevention from a successful replacement or restart unrelated consumers for proof.

See `references/native-runtime-integrity.md` for signal triage, same-version
artifact comparison, guarded atomic replacement and consumer-level verification.

## Layered CI and Runtime Evidence

Inspect both GitHub check runs and legacy commit statuses on the exact candidate head; no workflow does not mean no hosted gate. A passing local build or source review never clears a failed preview deployment. Compare current release-main evidence before calling a failure inherited, and recheck the full matrix after repairing the first blocker. Within authorized branch-update scope, refresh an old PR from already-fixed main with an expected-head guard rather than duplicating the fix; this is not merge permission.

If aggregate test-result checks interfere with Actions log retrieval, inspect their check-run annotations for exact failing tests. Reproduce manifest/lock mismatches with frozen installation before regenerating only the necessary lock delta. Diagnose environment restoration and unmocked network calls in test fixtures before weakening production validation or dropping coverage. An absent environment key must be restored by deletion, not assignment of `undefined`.

Match provenance to runtime class: editable Python services need declared source/launcher hashes, canonical import paths, actual consumer activation and a correlated native protocol probe—not a fictional web bundle. Keep local application, reverse-proxy and public-edge outcomes distinct, including client-dependent denials. Report only the exercised contract.

See `references/layered-ci-and-native-runtime-evidence.md` for guarded PR refresh, check-annotation diagnostics, frozen Bun lock repair, offline test isolation and native-runtime receipts.

## Typing-Only Verification Convergence

For minimal root typing repairs, capture compiler RED before each relevant fix; runtime preservation tests can pass before the change and must be labelled characterization coverage, not behavioral RED. Repair one root at a time because restored inference can expose real optional-property contract mismatches previously masked by `any`. Prefer sound generic annotations and narrowing over exclusions, ignores, whole-row casts or runtime changes. Keep the primary dependency tree untouched; when explicitly allowed, use temporary root AND package-workspace dependency symlinks with per-command pnpm overrides, then remove only those exact links after final verification. Deliver final source/config/test hashes and complete RED/GREEN evidence from the exact sibling candidate. Parent-owned review/release scope does not authorize builds into live `srv`, commits or pushes.

See `references/verification-root-typing.md` for dedicated Vitest alias-only isolation, Drizzle generic callable inference, environment narrowing, whitelist country lookups, no-DB metadata guards and temporary-dependency verification.

## Scoped Git Publishing Without Metadata Detours

Before the FIRST commit, inspect the repo-local author/committer identity, active
GitHub account and intended remote. Obtain numeric GitHub IDs or noreply addresses
from verified account metadata or an already verified configuration—never guess
them. Authentication, commit attribution and push destination are separate checks;
change only the authorized repository/profile, not global credentials.

John's request to commit and push is not permission to rewrite a published branch,
merge, deploy, or polish unrelated metadata. Do not add a force-push detour after a
successful push just to correct author attribution. Report a discovered metadata
issue and ask about history rewriting only if genuinely necessary; source/content
verification and authorized activation remain distinct deliverables. Approval for
activation does not imply approval for amend/force-push. A denied rewrite must not
be retried through another command; honor any explicit workflow pause and obtain
renewed scope before resuming the paused side effects.

See `references/scoped-git-publishing.md` for the identity preflight, reviewed-index
proof, remote verification and publishing-versus-activation closeout checklist.

## Current-Source Independent Review Triage

When John says to fix ONLY one finding and verify another against CURRENT hardened source, treat repair and verification as distinct scopes. Read the original review and snapshot hashes, inspect live source/tests, and reproduce the authorized defect with a behavioral RED before the minimal fix. Do not implement a review recommendation merely because its old reproduction succeeded. Already-passing hardening tests are coverage, not behavioral RED, and require no production correction.

Verify missing-evidence findings through normalization and the downstream parser with an adversarially high model judgment; keep unrelated fallback conditions valid so they cannot mask the guard under test. Preserve raw judgments separately from safe derived flags. Run the canonical tests/typecheck after the last edit, preserve unrelated dirty work, and report reproduced versus stale findings explicitly. For a preexisting untracked source file, a captured baseline hash plus an in-memory reverse of the exact patch can verify the minimal delta without resetting files.

See `references/current-source-review-triage.md` for the mixed-case SQL/summarizer regression, forced recovery-priority verification, and hash-based scope proof.

## Resolver Trust and Live Policy Activation

When John accepts a resolver's selections and rejects routine reconfirmation, repair both executable decision policy and canonical agent guidance. Consume a clear `matched` inventory identity directly; do not recheck its raw confidence or repeat "did you mean ...?" solely because speech transcription was garbled. Preserve genuine split/unknown/no-match/version-conflict checks, current-request provenance and operation authorization. Do not relax unrelated decision gates or infer worn shoes from history.

Treat "commit and change live behaviour" as two deliverables: prove the live consumer loads the changed source/guidance and actually create the authorized commit. A staged index is not a commit. Dispatch required independent review early, overlap useful verification/preparation, and validate its verdict against current file hashes. If dependent review is pending, report an explicitly incomplete checkpoint and retain the outstanding commit for the review-result continuation; do not manufacture progress with redundant probes or unrelated edits.

If a broad skill installer detects unrelated local drift, preserve it. Update only the authorized skill and its manifest entry after comparing the old target with canonical baseline/recorded hash; back up prior files and prove other installed knowledge stayed unchanged. Exercise the real profile-scoped skill loader and a read-only resolver call. Installed bytes and successful lookup do not prove physical Alexa answer capture or an import; never replay old requests for activation evidence.

For recurring response failures, inspect fresh request logs and deployed bytes before repeating a patch. Compare with both verified installation and pre-change backup. State absence of ingress only for the inspected time window; it does not establish an Amazon/microphone root cause. A reverted file and the identity of its writer are separate findings.

See `references/resolver-policy-live-activation.md` for the bounded RED/GREEN, scoped installation and release-evidence recipe.

## Source-Owned Skill Contract Repairs

When John explicitly requests canonical doctrine rather than memory/proposal-only learning, promote the accepted rules into the named repository-owned sources and regression tests; updating a proposal alone is not delivery. Keep confirmed representation changes separate from physical measurement truth, and metric-specific provenance separate from adjacent telemetry. Manufacturer guidance and user-accepted guidance are not per-event proof: an official URL or HTTP 200 does not verify the current article body. Label retrieval limits honestly and do not invent verified quotations. See `references/canonical-doctrine-provenance.md` for the reusable doctrine decision matrix and scoped verification recipe.

For repository guidance-only changes, test the missing policy contract RED before patching the source skill, then run GREEN and the requested typecheck. For installed-only references, validate their claims against current source contracts, preserve useful knowledge in the designated sibling candidate, and link it from the canonical SKILL.md so discovery is tested too. Preserve exact bytes when no correction is warranted. Under an explicit tool-call ceiling, budget discovery, RED, minimal GREEN, final tests/typecheck, new-file inspection and hashes up front; count nested calls conservatively and leave capacity for a fresh verification request. A parent-owned pre-publication handoff ends at the tested uncommitted candidate, not a PR, installation or release. Preserve existing skill edits and hash explicitly protected files before/after. Source contract tests prove guidance coverage, not live agent adherence. Never treat a source-only task as permission to modify installed profiles, import records, change confirmation deadlines or release anything. Anchor continuation and one-shot confirmations to the current receipt/question/answer, not archived requests; verified candidate identity is distinct from use and authorization.

If a fixture assumes an environment variable is absent, isolate the test process rather than changing unrelated production code or persistent credentials. Inspect the echoed runner command and run a direct canonical gate when fresh evidence is requested. See `references/source-skill-contracts.md` for source-contract TDD, pnpm argument forwarding, scoped environment cleanup and verification-evidence synchronization.

## Typed Semantic Routing and Read-Only Replays

John expects Jev to classify intent, select handlers/context and resolve semantic ambiguity quickly. Do not optimize latency by imposing a blanket "do not call Jev" rule on factual questions: Jev can select the lookup path while code retrieves facts and calculates numbers. An already-resolved command needs no redundant classification. Load `typesafe-ai` and consult its live documentation for the integration.

Batch independent judgments, but gate execution only on answers relevant to the selected branch. A decisive analysis action already establishes analysis intent; an uncertain duplicate Noul must not veto it. Preserve raw judgments separately from derived control flags, and retain primary-operation uncertainty checks rather than lowering all thresholds.

Replay representative historical instructions read-only, clearly distinguishing reconstructed wording from verbatim messages and pinning the original date/timezone. Historical examples and model verdicts never authorize mutations. Measure end-to-end latency separately from inference latency and report real outputs, not expected results. See `references/bounded-decision-clients.md` for the branch-specific composition and replay pattern.

## Scoped Parallel Repairs and Elapsed-Time Gates

When John assigns strict RED/GREEN work alongside other workers, treat the named file allowlist and ownership boundaries as hard constraints. Inspect the initial dirty state, preserve existing changes and mock seams, and make targeted patches only in assigned files. Tests that already pass are added coverage, not demonstrated RED/GREEN; a missing-module failure alone does not reproduce a timing defect. Run a behavioral RED before the relevant production change, then helper, existing, and full offline tests. Distinguish your own diff from other workers' changes and honor explicit no-commit/no-deploy/no-restart instructions.

For safety-sensitive blocking SDK calls, distinguish I/O timeout from actual elapsed budget. Use an absolute monotonic deadline capped by any remaining caller deadline, one globally guarded daemon intent-only worker, per-call results, and fail-closed late/error handling. A timeout must not release the slot while its worker is still alive; never let the worker dispatch actions. Retain the caller's postauthorization check.

For the bounded-worker design, race pitfalls, event-controlled tests, and review lessons, see `references/elapsed-budget-workers.md`.

For async handlers awaiting thread-backed Futures, caller cancellation is not worker completion. Retain busy-slot ownership until the raw Future finishes, transfer exactly-once cleanup and completion delivery to the existing callback, and re-raise `CancelledError` without emitting a normal response. Reproduce through the actual handler with event-blocked workers: cancel after worker startup, assert the next request remains busy, then verify one mocked delivery, one release and fresh admission after completion. Cover generation-tagged and plain follow-up policies when they differ. See `references/cancelled-handler-worker-ownership.md` for the deterministic RED/GREEN recipe and callback-registration race.

When a required JSON/hash closeout artifact is written after tests, honor any fresh-verification gate with a final direct canonical test run after that write. Keep historical logged results distinct from a later rerun; do not reopen unrelated implementation or infer commit/push/restart permission.

## Reviewed Native Plugin Policy Repairs

When John requests ONLY reviewed native-plugin gaps, preserve parent-owned skill
and transport files and keep repair distinct from deployment or playback. Use
vertical behavioral RED→GREEN slices, then the parent real-host integrations and
full repository suite. Reserve budget for packaging and the final verification
rather than starting optional hardening. For host-specific APIs, also load
`hermes-agent`; this subsection governs scoped engineering and evidence, not
Hermes configuration.

Prove native discovery through the real manifest scanner/loader; direct import
with a fabricated manifest is insufficient. Inspect context propagation at the
actual dispatch boundary: hook turn context may not reach registry handlers.
Separate readiness lifetime from authorization/receipt scope: session-ready
playback must be recognized by BOTH pre- and post-hooks, while current-turn,
request-bound lifecycle authorization remains enforced. Fail closed without
required host context and treat direct-handler session checks as supplemental.
A source-only reconciliation ends in the requested tested candidate, not an
unauthorized PR/install/restart. Preserve useful installed behavior using explicit
inert-tool exemptions rather than exempting unknown execution surfaces. See
`references/native-plugin-drift-reconciliation.md` for cross-turn real-hook TDD,
synthetic resolver-module isolation, personal-data ownership and full candidate
hash manifests. Use canonical command
forms and real helper receipt shapes, rejecting contradictory success fields.
Bind success logs to a matching request receipt in THIS turn and invalidate it
on failed retry; accepted dispatch is not confirmed physical playback. Preserve
benign inspection commands and describe keyword screening as cooperative policy,
not a sandbox. See `references/native-plugin-policy-tdd.md` for the host-path
regressions, receipt validation matrix, and terminal/Python lifecycle parsing.

## Repo Intake Checklist

When entering a repo:

- Read local instruction files first: `AGENTS.md`, `CLAUDE.md`, `.cursorrules`, and similar project rules.
- If `AGENTS.md` points to a durable project-memory directory, read its key files before coding: `project.md`, `conventions.md`, `decisions.md`, and `examples.md` when relevant.
- Identify package manager and lockfile: `pnpm-lock.yaml`, `package-lock.json`, `yarn.lock`, `bun.lockb`.
- Inspect scripts in `package.json` before inventing commands.
- Check framework signals:
  - Next.js: `next.config.*`, `app/`, `pages/`, `next` dependency.
  - TanStack Start: `@tanstack/start`, `app.config.*`, router entrypoints, Vite config.
  - MCP: `@modelcontextprotocol/sdk`, `mcp` server scripts, stdio/SSE/HTTP transport code.
- Check existing style system before adding new visual conventions: Tailwind config, CSS variables, component library, design tokens, shadcn/ui, Radix, custom primitives.
- Check tests/tooling: Vitest, Playwright, Jest, Testing Library, ESLint, TypeScript, Biome, Prettier.

## Frontend and UX Expectations

John cares about frontend and UX, so code changes should respect:

- Clear information hierarchy.
- Keyboard accessibility and focus states.
- Responsive behavior, not just desktop screenshots.
- Loading, empty, and error states.
- Consistent spacing, typography, and interaction feedback.
- Avoiding gratuitous animation or visual noise.
- Preserving existing design language unless explicitly redesigning.

When reviewing UI, be blunt: say what is awkward, inconsistent, slow, confusing, inaccessible, or visually cheap. Then fix it or propose a concrete fix.

## Next.js Workflow

Typical sequence:

1. Inspect `package.json` scripts and dependency versions.
2. Locate app router/pages router structure.
3. Make focused changes.
4. Run the strongest cheap verification first:
   - Typecheck if available.
   - Lint if configured.
   - Unit tests if relevant.
   - `next build` or project build script for final confidence when feasible.
5. For UI changes, run a local dev server when practical and inspect with browser tools or a direct HTTP smoke check.

Pitfalls:

- Do not assume App Router; verify `app/` vs `pages/`.
- Do not introduce client components unnecessarily. Use `'use client'` only when hooks/browser APIs/event handlers require it.
- Do not bypass framework conventions for routing, metadata, server actions, or data loading without cause.
- Watch for hydration mismatches when adding browser-only state.

## TanStack Start Workflow

Typical sequence:

1. Inspect router configuration and file-based route conventions.
2. Verify Vite/TanStack scripts from `package.json`.
3. Keep route loaders/actions and client components aligned with existing patterns.
4. Run typecheck/build scripts because TanStack Start projects can surface integration errors late.
5. Smoke-test important routes locally when possible.

Pitfalls:

- Do not assume Next.js conventions in a TanStack Start app.
- Check route generation/typegen expectations before renaming route files.
- Be careful with server/client boundaries and data serialization.

## Local MCP Server Workflow

For MCP server work:

1. Identify transport: stdio, SSE, streamable HTTP, or framework-specific wrapper.
2. Inspect tool/resource/prompt registration patterns.
3. Run the server locally with its intended command.
4. Probe it with the project’s configured client or a minimal MCP client script if available.
5. Verify tool schemas and returned content shape, not just process startup.

Pitfalls:

- A server that starts is not necessarily a working MCP server. Exercise at least one tool/resource/prompt.
- Do not hardcode absolute VM paths unless the project already does.
- Keep credentials and host-specific values in env/config, not source.
- Prefer the already-configured native MCP tools for the authorized consumer. A live-server inspection does not itself authorize adding a server to Hermes, changing another profile, or reviving a deliberately retired integration. Register a server only when configuration is actually requested, using current Hermes documentation and the named profile; never automatically add it to default or unrelated profiles.
- For bounded protocol verification without persistent configuration changes, an existing official MCP SDK client can perform `initialize` and `tools/list` over the declared transport. Record the actual server identity and schema/tool count. This proves protocol discovery—not authenticated access, returned business data, or a successful tool operation. Do not invoke login, imports, notifications, playback or other effectful tools merely to strengthen a smoke test. A raw HTTP status alone is weaker transport evidence.
- `hermes mcp add` is interactive. To script it non-interactively, pipe answers: `printf "n\na\n" | hermes mcp add <name> --url <url>` (n = no auth, a = enable all tools).
- The default profile needs the GitHub MCP server (`@modelcontextprotocol/server-github`) configured before native `mcp_github_*` tools are available. The `patch` tool is blocked from writing `config.yaml` directly (security policy). Use `hermes config set` with dot-notation instead: `hermes config set mcp_servers.github.command npx`, `hermes config set mcp_servers.github.args '["-y","@modelcontextprotocol/server-github"]'`, `hermes config set mcp_servers.github.env.GITHUB_PERSONAL_ACCESS_TOKEN '${GH_TOKEN}'`, `hermes config set mcp_servers.github.timeout 60`, `hermes config set mcp_servers.github.enabled true`. Token reference must match an env var the profile already sources. A `/reset` or gateway restart is required to pick up the new MCP server.

## Canonical Workspace and Running-Service Convergence

When John asks to remove a legacy implementation or make a workspace, GitHub `main`, and a running service match, do not equate “legacy” with “the existing workspace.” First identify the canonical deployment boundary from the live unit, process cwd, Git remote, branch, and wrapper conventions. The canonical workspace may contain the modern implementation while only a stale branch, wrapper, unit, or deployment path is legacy.

An explicitly authorized release is one end-to-end task, not a series of optional follow-ups. When John asks for a clean local version on GitHub main, commit, push, deployment and gateway restart, execute every named layer and verify convergence before calling it done. Do not keep repeating "no commit/push/deploy/restart" after authorization; report those as outstanding deliverables until completed. Conversely, a working local CLI or installed skill is not automatically a deployed web app, and review approval alone is not release permission.

Use existing package scripts and scoped service commands. Inspect their actual output destinations before building: a production script may write directly into the live wrapper runtime. Rebuild from the final main checkout after branch promotion, verify skill snapshots again AFTER gateway shutdown/restart (shutdown hooks can edit them), and confirm platform connection states rather than just a running PID. Keep cleanup minimal: classify loose files, preserve uncertain one-off mutation scripts outside Git, and stage reusable source/tests/knowledge explicitly instead of blindly adding everything.

For provenance-only repair, first identify the runtime class and the evidence actually missing; do not invent a source defect or rebuild a healthy vendor database to satisfy a generic UNKNOWN label. A fresh build receipt must follow a real build from verified clean release main and cover the declared emitted tree, not just its entrypoint. Keep the previous successful output until replacement compilation succeeds; use a supported staging-output override where available, but retain the project's canonical deployment command when it owns install/restart. Before trusting an environment-variable staging override, inspect the exact package script and the corresponding output-path key in its sourced env file without exposing secrets: `VAR=stage pnpm build` loses when that script subsequently runs `. prod.env` and resets VAR. A dotenv loader and shell sourcing have different precedence. Use a documented builder CLI override or preserve the existing runtime before an in-place canonical build; confirm the emitted destination from real build logs and file existence. Never claim a staging build or prior-output backup that did not happen. Recheck source identity after building, verify the actual new consumer process plus local/public readiness, and hash-read back the delivered files. Attribute scratch-file disappearance or other concurrent repairs only when their actor is known.

For receipt-only refreshes after reboot or guidance-only changes, preserve the original build commit/time and prove the declared artifacts still match before binding a fresh PID, launcher, mapped executable and readiness observation. Do not rebuild a healthy application or relabel old artifacts with current main merely because skills/tests changed. Keep canonical Python/data-input receipts and separately built JavaScript distributions distinct; update established receipt consumers, not just a new filename. See `references/fresh-build-provenance-and-activation.md` for bounded rebind evidence and browser-versus-edge checks.

Immediately before source-owned skill installation, re-inventory ALL managed files, not just newly unowned references. Additional differences require preservation, classification and a complete current-snapshot review; mtimes alone do not establish concurrent edits or their author. When released source already equals installed bytes, prefer normal installer manifest adoption over manual replacement. See `references/installed-skill-convergence.md` for this no-content-write path.

Treat checkpoint prose as an evidence artifact too: copy full SHAs, run IDs and backup paths from actual tool output or saved receipts, never reconstruct them from short prefixes, approximate timestamps or compressed summaries. Read back corrections before reporting completion. While a prerequisite review is pending, perform only necessary independent work; do not fill the wait with duplicate reviews, increasingly broad audits or repeated partial-status messages.

Plan consumer activation before installing gateway code. Separate verification, file installation, and service control into independently observable steps: a rejected compound command does not prove its earlier clauses ran. Diagnose the exact target/profile and denial scope; respect the block without converting it into a permanent capability claim or routing around it. Keep installed-but-not-restarted work explicitly incomplete and continue only unrelated authorized work. Fresh CLI plugin discovery does not prove an existing gateway loaded new code.

See `references/authorized-release-closeout.md` for the clean-main release proof matrix, last-edit verification ordering, and app-versus-gateway boundary, and `references/fresh-build-provenance-and-activation.md` for bounded artifact receipts, canonical deployment/staging, concurrent scratch-state checks and activation-block handling.

For settled production, enforce **verified source → PR or authorized direct-main change → verified remote main → clean synchronized checkout → production build/install → restart → runtime proof**. An open PR is not a release. Primary `<project>.workspace/<project>` checkouts remain clean on synchronized main; pending feature work belongs in a sibling worktree with a published PR. Approval previews generally use https://4321.anthood.net or https://3000.anthood.net, never the stable production service; verify which project actually owns the shared preview slot. Non-web skills/plugins use isolated mocked/test-profile checks unless John explicitly authorizes a temporary production trial. Collaboration with WRITE access to John's repository uses same-repository branches/PRs, not a redundant agent fork. When approval is needed, give John the exact PR URL and explain what is blocked—never leave unpublished local work labelled as awaiting approval. A request to reconcile existing drift is not satisfied by an audit report or a policy update: complete the authorized publication/checkout repair, and distinguish any approval-gated deployment still outstanding. Inspect live artifact destinations before any build; overwriting `srv/` is a deployment effect even before restart. Separate source-checkout drift, installed-file drift, deployed-artifact drift and unknown in-memory provenance. Check all remotes: `origin` may be upstream while a separate fork owns production main. Compare installed plugins/skills to BOTH release-main blobs and working-tree bytes, preserving installed-only changes. A feature branch does not prove a separate built service runs that feature; a clean main checkout does not prove old artifacts or installed copies match. See `references/canonical-service-git-convergence.md` for the read-only inventory, byte-comparison and release-gate procedure.

### Read-only convergence monitoring is not reconciliation authorization

John wants one daily project/service housekeeping job with explicit Telegram delivery and scoped confirmation requests—not automatic repair or repeated audit chatter. Separate an initial forensic baseline from bounded daily delta checks. Verify both a real actionable delivery and a subsequent unchanged-state silent run; creating a job or writing a report is not delivery proof. Keep monitoring tools and post-task behavior within the read-only contract, including no automatic skill/profile edits. Preserve the existing email job and approved Coder release workflow rather than duplicating them. A prompt's time/tool budget is a target, not an enforced deadline: use bounded collection and report actual unchecked scope instead of pretending the scan completed within its limit.

For John's scheduled project/service housekeeping, the monitoring-only scope overrides all promotion, build, test, cleanup and service-control steps below. Discover all workspace primaries, sibling Git worktrees, production services/timers and source-owned native installs. Query the declared release main directly with bounded argument-array subprocesses, `GIT_OPTIONAL_LOCKS=0` and at most six parallel remote queries. Never fetch or execute project code during a read-only scan; use immutable GitHub tree/blob APIs when today's remote-main object is unavailable locally. Write only to the explicitly permitted report/state directory and never create another cron job.

Keep confirmed checkout/installed/artifact drift separate from PROVENANCE UNKNOWN. Identify actual preview process/port/unit ownership; shared-slot HTTP success is not a candidate preview. Check closed/merged PR history before labelling a retained sibling worktree as pending or demanding publication. Native plugin/skill approval can require isolated mocked/test-profile verification instead of a web preview; never substitute production integration or playback tests.

Treat a cross-project scan as a versioned snapshot, not an atomic view of the machine. Before delivering, recheck relevant installed/artifact hashes and source HEADs. If another worker merges or deploys during collection, refresh that project's authoritative main, PR reviews/status, source/installed comparisons, receipts and unit/PID observations together. Do not ask for approval of an already-approved merged PR or duplicate the deployment. Bound refresh attempts; report continuing churn as concurrent release / provenance uncertainty rather than certifying convergence. Jev judgments belong to their supplied evidence snapshot and must be refreshed or explicitly superseded when that evidence changes; they cannot suppress deterministic violations or grant deployment permission.

Notification state must use stable fingerprints (issue, source/runtime revisions, relevant file hashes and PR/check/review state—not scan timestamps). Notify new/material findings and remind unchanged unresolved findings at most weekly. Suppress only an actual bounded John acknowledgment, never silence interpreted as consent. Clear an issue only with fresh issue-specific convergence evidence: a merged PR can resolve a pending-approval finding without resolving installed-byte drift. Keep provisional in-run snapshots separate from the previous delivered state, then commit the final notification state once after last evidence verification so refreshes do not suppress undelivered findings. Deliver a concise decision handoff; if nothing is new/material/due, use exactly `[SILENT]` when the scheduler requests it.

See `references/read-only-convergence-monitoring.md` for the bounded collector, systemd-template and hidden-artifact pitfalls, live-release invalidation, and source/install boundary checklist.

### One-project drift repair and explicit promotion authorization

When John replies to a quoted housekeeping report with a named project or says “next,” anchor scope to that report and the last completed project—not an earlier voice/debugging thread. Work one project at a time, state the selected project, and inspect its fresh Git/service state. Do not restart unrelated gateways or revive historical fixes. For a clean stale-main checkout, fetch, prove a fast-forward is possible, synchronize main, and verify remote equality; distinguish this from deployed-artifact convergence.

When John explicitly says to merge the running branch into main, check it out, restart the service from main, and clean up, execute that bounded merge/release sequence. Do not offer rollback as the default, ask the same permission again, or stop at a PR handoff. Respect repository protections and any separately required GitHub approval; a blocked policy gate is a real blocker, not permission to bypass it. This instruction is not blanket permission for other projects. Inspect the complete branch delta, current PR head/state/checks, dirty state and worktrees; run the canonical tests; merge the exact verified head; synchronize clean primary main; rerun verification on merged main; restart only the named service; prove its process cwd and local/public health; then remove only proven-merged redundant refs/worktrees. Preserve commits with a merge commit when ancestry-based cleanup is useful and repository policy permits it.

Never claim a feature worktree was removed when the feature branch occupied the primary checkout: report that no separate worktree existed and that the merged branch was deleted. Service startup and health responses prove readiness, not an exercised authenticated webhook or every runtime behavior. Report those evidence limits accurately, and do not invent hosted CI when no checks/runs exist.

When John expands the quoted audit scope with “fix all of this, you have permission,” maintain an explicit queue of those findings and complete authorized repairs sequentially; do not turn it into another open-ended permission loop or treat an intermediate PR/checkpoint as completion. Keep repository protections and independent verification intact. “You can approve it too” permits recording the scoped review with an available authorized non-author identity; it does not establish permanent self-approval permission. A later task change supersedes the repair queue.

A user-selected fork is the release authority even when `origin` names upstream. Verify its live main and existing branch tracking; do not rename remotes just for appearances. Carry the explicit decision into the existing monitor's policy so tomorrow's audit does not re-open the same authority question. Keep that monitor read-only. Classify inactive backups separately, archive them outside live plugin/skill discovery roots with hash readback, and never mistake backup debris or already-merged worktrees for unpublished production code.

Dispatch each prerequisite review as a bounded, independent task rather than tying a small release blocker to an unrelated cross-project batch. Supply immutable heads/hashes or the stable candidate worktree; relocating dirty primary work while reviewers inspect it requires updating their evidence target or rejecting stale results. Continue useful independent work, then resume the exact outstanding merge/install/restart steps when the matching result arrives. Pending delegation is not a completed repair.

After a pause or user-performed reboot, refresh facts before resuming that queue: current PR heads/checks/reviews, source main, actual PIDs/start times and the latest real oneshot execution can supersede old blockers. Do not restart an already-activated consumer or replay a mutating validator merely to replace stale evidence. A later success does not erase the historical failure; retain both with timestamps. If “those drifts” follows a different troubleshooting topic, clarify the materially different scope once, then execute the selected queue without repeated permission requests. A later skill-library-only instruction pauses operational continuation: a background callback supplies evidence, not permission to merge or deploy during that turn.

For plugin activation, prefer a supported authenticated read-only capability endpoint served by the identified live gateway over a fresh CLI process or unsolicited playback. Correlate the responding PID, installed hashes and registered plugin toolset. Report live registration separately from exercised hooks, an agent policy turn, dispatch success and physical voice/playback. See `references/fresh-build-provenance-and-activation.md` for response-shape normalization and post-reboot receipt refresh.

Before retiring a conflicted or squash-merged worktree, preserve its actual worktree files, index/rebase metadata and recoverable refs; prove content equivalence to release main separately from ancestry. `git branch -d` is not that proof: it may accept a branch merged into its configured upstream but not production main. Check against the explicit release SHA before deletion, retain unique work, and remove temporary dependency symlinks only after verifying their exact targets—never force-remove a worktree because a shared modules link appears untracked.

Classify installed-only content by role: actively referenced adapters belong in reviewed canonical source; mutable personal vocabulary stays profile-owned; superseded mutation/logging helpers are quarantined with hash verification, not revived merely to eliminate an ownership warning. For readiness-policy repairs, test the complete pre-hook → dispatch result → post-hook receipt → lifecycle path across turns. Session readiness must not accidentally weaken turn/request-bound authorization or receipt validation.

See `references/one-project-drift-promotion.md` for the bounded merge-to-main, runtime verification and cleanup recipe, and `references/audit-authority-and-bounded-repair.md` for fork authority, archive/ownership classification, conflicted-worktree recovery, isolated dependency checks and artifact-equivalence evidence.

### Scoped approval and reconciliation closeout

John expects synchronization to close its evidence trail, not merely align a checkout. When a quoted audit recurs after a previous sync, inspect the complete requested action and historical/current evidence before explaining why. Approval of a verification-only Coder handoff is not approval to merge its mentioned PR or deploy. For workflow-only source changes, preserve original build provenance and append verified, separately dated equivalence observations rather than rebuilding or restamping artifacts. Verify complete declared inventories, actual worker outputs and current consumer state; distinguish a resolved receipt gap from an inherited failing candidate test. A previously blocked activation may already have completed externally—refresh process/mount/startup/health evidence before repeating service control. See `references/scoped-reconciliation-closeout.md` for scope extraction, immutable receipt reconciliation, same-environment dated-fixture controls, named-profile handoff verification and bounded completion wording.

### Evidence-bound answers to “is this clean now?”

When John replies to a quoted audit, verify that exact finding against fresh authoritative source and the actual installed target before answering. A clean checkout or successful web rebuild does not clear an installed-skill mismatch. Scope “fixed” to the layer proved; do not turn partial progress into “the layers are clean.” If an earlier completion claim was false, correct it directly with observed facts rather than repeating reassurance or asking which already-authorized repair John wants first.

Treat completion as a verified postcondition, not the intended end of a command. A batch that prepares receipts but fails before its write loop has written none; an error after push can instead mean publication succeeded but metadata readback failed. Inspect each actual side effect and read back every claimed artifact before reporting it. Reconcile final wording with the latest raw tool results, not a prior optimistic summary. Classify historical failed oneshots separately from current readiness; do not run a mutating repair merely to erase an old failure.

“Fix it, make sure main reflects latest” requires preserving and validating installed knowledge, releasing corrected source, synchronizing main, and verifying the scoped installation—not merely publishing a PR. Resume outstanding steps on the matching independent-review callback while that task remains authorized. Technical review, actual repository approval requirements and permission to use another account are separate: never invent a human approval or an unnecessary gate.

See `references/installed-skill-convergence.md` for semantic reconciliation, hash-guarded atomic replacement and final source/install closeout.

### Formatting drift, private-data ownership and fresh capability proof

For installed Python byte mismatches, compare the actual diff and parsed AST before treating them as behavior changes. Back up and hash-guard any authorized formatting-only replacement, then run normal installer adoption and verify the complete source/installed/manifest vector; a post-copy installer `changed: []` does not mean no content changed. Do not restart an otherwise healthy consumer solely for cosmetic normalization. Search the actual consumer repository's released documentation before flagging an installed-only file as unowned: private recognition data can be intentionally profile-owned even when the domain repository omits it. Preserve private entries without publishing them.

For stale gateway receipts, prefer fresh authenticated read-only health/toolset evidence tied to the unit's current PID and listener over an unnecessary restart or synthetic agent/playback request. Discover profile API configuration and privately loaded dotenv credentials without printing secrets; absence from `/proc/PID/environ` does not prove a startup-loaded key is unavailable. Inspect tests for external synthesis/device/service effects BEFORE broad host verification, and report an explicitly excluded offline run separately from any full-suite provider failure.

See `references/formatting-drift-and-live-capability-proof.md` for the hash-guarded reconciliation, cross-repository data-ownership evidence, current-PID REST probe, receipt refresh and verification limits.

### Installed-skill drift: preserve knowledge before convergence

A byte mismatch is not automatically an outdated install. Compare installed files with authoritative main, the install manifest and retained worktrees. Separate formatting-only helper changes, newer guidance, historical snapshots and unowned installed-only files. Validate newer guidance against real command/schema contracts before adopting it; do not canonize unsupported assertions just because an agent installed them. Preserve useful guidance in a sibling source worktree and make a byte-preserving backup outside the active skill tree. Never blindly reinstall main over newer knowledge or bypass an installer's divergence refusal.

Verify with installer regression tests, isolated install/verify and the real Hermes loader against an isolated HERMES_HOME. These prove packaging/discovery, not live agent compliance or physical answer capture. Keep primary main clean while publishing the complete candidate PR; verify its head, requested reviewer and hosted CI. Authorization to reconcile a named profile permits that scoped work, but does not waive a separately required GitHub approval. Name the actual remaining gate; do not mark production synchronization completed while a candidate is unmerged. After release approval, install from verified main, recheck managed bytes and manifest, and preserve or archive classified installed-only knowledge. Restart only an explicitly authorized consumer when needed.

When John explicitly authorizes recording the scoped PR approval, check the authenticated author/reviewer identities rather than stopping at a self-approval restriction. Use available, authorized non-author credentials for that command only, verify the recorded approval and exact reviewed head, and keep the active Coder identity unchanged. Delegated approval is scoped to that PR, not standing release permission. After each push, verify checks belong to the new head; an immediately returned green check can still describe the previous commit.

If a reviewed document intentionally differs from the installed copy, inspect the installer's guard, back up and validate the exact pre-change target hash, then replace only the authorized document from released main and run normal installation/manifest verification. Do not globally disable divergent-file protection. Fresh profile-loader success proves discovery, not existing-session adherence. Report full local lint failures from Git-ignored scratch scripts separately from narrowed source checks; preserve uncertain scratch work rather than rewriting or deleting it to manufacture a green gate.

Before labelling retained worktrees as pending candidates, inspect closed/merged PR history and prove their heads are included in authoritative main. Clean merged review/feature worktrees are cleanup candidates, not missing-PR findings. Remove only proven-redundant worktrees; retain the new unmerged reconciliation candidate.

See `references/installed-skill-convergence.md` for classification, isolated verification, release gates and safe cleanup.

### Reconciliation must end in a real handoff

When John says “lmk when there is a PR,” publish and verify the actual PR URL, exact head and requested reviewer before notifying success; suppress routine progress callbacks unless he asks for status or a genuine blocker requires attention. A one-shot worker exiting zero with an asynchronous review pending is unfinished work, not a successful handoff: a live supervisor retains publication ownership. Specify the parseable review schema before the first dispatch and compare frozen hashes before resuming commit/push. After a workflow/test-only merge, preserve the original build history and append freshly verified source-equivalence observations instead of inventing a rebuild or leaving reconciliation records stale. See [evidence-complete handoffs](references/evidence-complete-handoffs.md) for publication ownership, aging-date fixture RED/GREEN, offline HTTP-test loopback, receipt reconciliation and fresh activation checks.

When John asks why dirty source or a feature branch is STILL in the primary repo, do not answer with another audit or policy update. Complete the authorized source publication and checkout repair. Keep primary checkouts clean on main while pending work lives in sibling worktrees; move the candidate there BEFORE asynchronous review so restoring main does not invalidate the review. Finish lint/format/docs edits before freezing the snapshot. Do not hold primary-main cleanup hostage to production merge approval when it can be completed safely and independently.

Name the actual blocker. No published PR means nothing is awaiting John's GitHub approval. A partial draft based on an older remote head is not a complete handoff: verify that the PR contains the entire intended candidate before marking it ready. Give John its exact URL, readiness, verification limits and approval-gated next step. Verify the requested-reviewer state from GitHub after creation/edit; a successful CLI command or returned URL alone does not prove that the review request was recorded. If assignment is rejected, diagnose the actual API response, deliver the direct PR link, and state the notification blocker without changing repository access unless authorized. When John reports access changed, recheck accepted collaborator permissions and pending invitations, retry the same scoped review request if eligible, and verify GitHub's requested-reviewer list. Retire the previous blocker after observed success; do not carry a resolved invitation/permission state forward as a standing limitation. Do not silently call it a successful approval handoff. Keep tests-passed, PR-published, primary-main-restored and production-converged as separate completion states; never mark the task completed while one of its required states is still outstanding. Continue outstanding work on the review-result callback instead of treating a checkpoint as abandonment.

Treat “address discrepancies and assign review” as both a repair and an observable GitHub review-request deliverable; an internal reviewer verdict is not the human assignment. For shared baseline fixes, green checks on the repair PR do not clear red dependent PR heads.

When John says “they have been approved,” immediately refresh the named PRs' exact-head reviews, merge state and all hosted gates. Retire stale approval blockers: an already-merged PR needs clean main synchronization, not another merge or review request. Continue authorized downstream branch refreshes and verify their NEW heads; neither the baseline's approval nor its green checks transfers to dependency PRs. Discover each PR's actual remote head branch—local worktree branch names can differ. A failed preview remains a release blocker after source approval. A background watcher's outer exit status is not proof every nested check succeeded; read each result and recheck exact-head statuses before reporting green. See `references/reconciliation-review-handoffs.md` for approval continuations, guarded dependent updates, squash-merge cleanup, verified human assignment and baseline lint comparison.

Required sequence:

1. **Reconcile before deleting:** inspect local branch/HEAD, `origin/main`, dirty index and worktree, stashes, service unit/ExecStart, process cwd/cmdline, and built-artifact timestamps. State exactly which layers diverge.
2. **Resolve dirty state properly:** do not preserve a dirty tree, feature branch, or stash as a vague “fallback.” Compare suspicious files to HEAD byte-for-byte. If the worktree already matches HEAD and only the index is mangled, normalize the index without touching files. Otherwise identify and test real changes before committing or deliberately removing them.
3. **Publish, then promote only with authorization:** audit every commit ahead of the intended release main and run the project gate. Publish the complete scoped PR and notify John when review/approval is needed. While approval is pending, preserve the candidate in its sibling worktree and restore the primary checkout to clean synchronized main where safe; this is checkout reconciliation, not deployment. Only after the exact merge/direct-main push is authorized, promote the source and prove local main equals verified remote main.
4. **Version operations with the code:** service units, launchers, login/recovery coordinators, and their tests belong in the canonical repository. Keep only secrets/runtime env outside Git. Remove duplicate wrapper launchers and stale executable references after the committed replacements are live.
5. **Fail closed on deployment drift:** a long-lived service launcher should refuse dirty, non-main, or locally unpushed checkouts when that repository is the declared production source. Point systemd at the committed unit/launcher rather than an unversioned copy.
6. **Exercise the real runtime:** rebuild from the final checkout, restart the service, verify process cwd and unit source, exercise protocol discovery plus an authenticated operation, and trigger the real cron/timer—not merely the underlying script.
7. **Handle startup separately from auth failure:** a session watchdog must distinguish transport/readiness failure from an expired session. Briefly poll readiness; never submit credentials merely because a service is still starting.
8. **Follow release automation to its final SHA:** a green CI job may push a version-bump/release commit after the initiating commit. After the workflow finishes, fetch and fast-forward again, rebuild/restart from the release SHA, and re-prove local HEAD = remote `main` = running deployment.
9. **Finish clean:** zero uncommitted changes in affected repos, zero divergence, no obsolete feature refs/stashes, no stale active references, green CI/release, and a final authenticated runtime check.

Pitfall: if John says “remove the legacy version,” deleting the canonical workspace/service before identifying what is actually legacy is destructive and architecturally wrong. Usually the removable pieces are duplicate recovery paths, old branches/stashes, unversioned wrappers, disabled rollback units, or stale documentation—not the canonical workspace itself.

For the command-level inventory, mangled-index diagnosis, versioned systemd pattern, readiness-vs-auth watchdog contract, release-workflow trap, and final proof matrix, see `references/canonical-service-git-convergence.md`.

## Evidence-Synchronized Handoffs for Scoped TDD

For binary-to-existing-contract decoder work, agree the parent-callable API and DTO/provenance rules before adding fields; a helpful new namespace is still an unapproved contract extension. Honor directory-only scope for exploratory reads as well as writes unless external inspection is explicitly permitted. Use sanitized synthetic binary bytes through the real parser, verify profile message IDs/scales/enums before counting behavioral RED, and keep one mapping behavior per vertical slice. Reserve final-test and required read-only parity capacity before optional hardening. Metadata inspection is not offline decoder parity, and synthetic success is not canonical provider parity. Resource-limit tests must explicitly prove decompression was not called; a sanitized catch-all error must not turn a mocked AssertionError into false GREEN. Never commit raw personal health exports. See `references/binary-decoder-contract-tdd.md` for FIT fixture construction, native/developer identity, zone-boundary uncertainty, ZIP safety and interrupted closeout.

For credential-bearing CLI consumer migrations, prove env-file path propagation through the actual service → gateway → subprocess boundary with a temporary executable fixture, not just constructor assertions. Keep secrets out of argv/diagnostics, repositories mocked, and task files temporary. Preserve identity/date/sport checks, ambiguity and authorization gates. Mark unsupported optional context explicitly unavailable; do not replace it with invented evidence or retry retired routes. Paginated discovery must deduplicate identities and fail closed at its bound rather than certify a partial search as unique. See `references/cli-consumer-contract-tdd.md` for the vertical-slice and evidence recipe.

For backend migration tests, fail closed at the network boundary even during RED: inject a transport that rejects unexpected requests before invoking credential-bearing code. Missing mocks must not let a failing regression test contact the real provider. When retiring helpers, discover their imports in the full existing suite early; an out-of-ownership test dependency is an integration handoff, not permission to restore obsolete behavior or silently omit the failing module. Report exact runner summaries and source/log hashes when requested, distinguishing real passed tests from discovery-error placeholders. See `references/cli-backend-migration-tdd.md` for provider-route adaptations, shared cache concurrency and fresh ad-hoc evidence.

For backend migrations, establish an acceptance matrix from the actual request before the first production edit. Prioritize a CLI-to-transport tracer bullet over disconnected helper scaffolding; budget dependency/lockfile retirement, help/docs and existing-command regressions as required deliverables, not optional cleanup after hardening. Apply each minimal GREEN coherently instead of consuming many calls on single-line edits. Mocked endpoint success is not evidence that the provider supports that route. At handoff, distinguish confirmed requirements from unverified assumptions; do not invent new blockers. See `references/cli-backend-migration-tdd.md` for credential-safe HTTP/cache testing, legacy retirement and bounded integration gates.

For concurrent worker tasks, John's explicit file allowlist and no-build/no-install/no-commit restrictions override generic full-suite/build/commit recommendations. Use vertical behavioral RED→GREEN slices and the narrow authorized regression suite. Coordinate through the supplied shared API; do not create or modify a coworker's module to unblock your own tests.

After a pause or denied command, resume only within renewed authorization. Before the final reply, reconcile the latest tool results, files actually edited, remaining requirements, and task status. **Never reuse a stale blocker/completion summary:** later successful verification supersedes an earlier denial report. Conversely, passing the current tests does not mean all requested features were implemented. Report exact command, test counts, exit status, warnings, and remaining gaps separately. When a later request authorizes verification only, do not treat it as permission for unrelated changes or release actions.

For strict vertical TDD, keep one behavioral RED→GREEN slice at a time; a batch of separately named new behaviors is not a vertical slice. Record missing-module failures as scaffolding failures with zero executed assertions, not behavioral RED counts. After the last production patch, rerun verification before handing off; earlier greens do not cover later edits. Keep new verification-only authorization distinct from authorization to resume unrelated implementation.

Reserve tool/execution budget for the final GREEN, authorized regression/typecheck gates and diff review. Do not begin an optional new slice when it could leave the newest patch untested. If interrupted, label that patch unverified and the delivery incomplete; never let earlier passing counts imply coverage of subsequent edits.

Treat a required context/type expansion as an indivisible consumer-wiring slice: its producer, service call site, response parser and returned payload must all be updated and exercised before starting another behavior. A helper with a new required field is not integrated while its real caller still constructs the old shape. Use one coherent multi-file patch for the minimal GREEN where practical, rather than spending many calls on single-import/single-line edits. Reserve the canonical suite early; helper tests or an earlier service GREEN do not satisfy a final canonical-test request. If the parent owns docs/profile installation/live probes, read their artifacts as needed but keep writes within app source/tests and hand off precise tested-versus-unverified status. See `references/consumer-wiring-vertical-tdd.md` for the analysis-preflight integration pattern and interrupted-slice pitfalls.

For confirmed existing-record corrections, bind durable approval to the operation and pinned old/new identities, reject cross-operation approvals before effects, and verify the real transaction adapter/readback rather than just an injected stub. Historical observations must retain their original identity; derived conclusions need a persistent review state. Validate readback cardinality before predicates—an empty array can make `some` checks falsely certify success. Distinguish mocked SQL contract tests from actual datastore integration. See `references/confirmed-correction-workflows.md` for the bounded mutation design, vertical test sequence, fixture pitfalls and exact-evidence handoff.

For injected typed-decision clients, whole-operation timeout/body/fallback tests, identity-versus-suitability boundaries, and condition-matched evidence ranking, see `references/bounded-decision-clients.md`. It distinguishes verified results from unfinished safeguards; do not treat a syntactically valid model score as evidence that was never supplied.

For context-propagation bugs, read existing tests first and assert at the real consumer boundary (for example, the injected runner's request state), not just a standalone filter. Fixtures must use the producer's actual enum/date shapes, include same-date completed evidence and wrong-date prescriptions as distractors, and assert the exact retained object. Preserve explicit missing-context representation; never synthesize a plan from a completed activity or nearby date. Test each newly required behavior with its own RED→GREEN cycle; already-passing absence guards are coverage, not behavioral RED.

When using package scripts for verification, inspect the echoed underlying command to confirm flags and file filters reached the runner. With pnpm, `pnpm run test --run <file>` forwards the flags; an extra `--` can become a literal runner argument and defeat narrowing. In Vitest `it.each`, wrap array-valued fixtures in objects (e.g. `{calendar: []}`) to avoid array rows becoming positional arguments. See `references/context-propagation-tdd.md` for the bounded runner-state regression pattern and config-isolated verification recipe.

Injected semantic-runner fixtures prove batching, contracts, response validation, and propagation—not that a live model correctly understands pain, negation, or workout intent. Keep deterministic numerical evidence tests separate from semantic contract tests and explicitly label any unperformed live evaluation.

See `references/scoped-feature-extraction-tdd.md` for source-provenance, time-series validation, semantic-classification, and final-handoff lessons from the workout/note extraction task.

## Managed Credential Overrides and Offline Regression Gates

For long-lived overrides, distinguish pinned routing from credential ownership at the producer. Refresh current managed keys and pools together; preserve explicit keys/endpoints and propagate ownership through typed commands, picker callbacks and rehydration. Test the real consumer chain and initial-auth-failure recovery, not only a hand-built override. A resolver returning a fresh pool does not prove the cached agent uses it: exercise unchanged-token cache reuse, assert pool identity with `is`, and preserve the frozen prompt rather than adding pool-object identity to cache invalidation. Rebind only a coherent active provider/endpoint; test fallback ownership separately. A transient same-provider switch-resolution failure must fail safely or preserve managed provenance, never commit an unmanaged stale override. Test failure followed by recovery through the real handler, initializing the session activity clock so unrelated inactivity recovery does not erase the fixture. Audit actual async callers of newly blocking resolution—including image-routing wrappers and hygiene paths—and prove loop responsiveness with an event-blocked resolver and heartbeat, not just a to-thread spy. Install network rejection BEFORE behavioral RED: a clean environment does not prevent existing discovery tests from probing localhost. Match isolation to the test class: a blanket INET blocker also breaks legitimate loopback relay/server fixtures, so a focused offline gate is not evidence for a full gateway suite. Use the canonical hermetic per-file runner early; compare exact failure identities against unchanged source under identical isolation. Stub optional session-store results such as `get_model_override()` explicitly to `None` when that is the fixture's contract; never let nested truthy mocks invent managed providers or weaken production checks to accommodate them. Inspect per-file setup/collection outcomes as well as aggregate summaries. Freeze candidate bytes before dispatching review, reserve closeout budget for requested hashes/publication, and do not start increasingly broad diagnostic suites merely to fill the review wait. Source-only candidate verification never authorizes installation or restart.

See `references/managed-credential-refresh-tdd.md` for the ownership matrix, vertical RED/GREEN recipe, offline pytest plugin/CLI-argv collision workaround, and bounded evidence handoff. Use `hermes-agent` alongside this engineering guidance for actual Hermes internals.

## Persisted Session Recovery and Bounded Candidate Delivery

John's model-policy contract: fallback is temporary, never a silent permanent
primary change. On the next instruction after **more than 24 hours since the last
user instruction in that conversation**, try the configured primary first again.
Exactly 24 hours does not cross the boundary. Expire temporary selection and
cached fallback state without interrupting an active turn or bypassing genuine
provider limits. Permanent primary changes require explicit intent; ordinary trial
selections must not rewrite the profile default. Memory or prompt instructions
alone do not enforce this lifecycle policy.

For a reported fallback drift, distinguish automatic failover from a typed/picker
selection persisted into config. Correlate the first actual API call, switch logs,
config modification time, saved overrides and the handler's persistence behavior.
Do not attribute a switch to a person merely because their chat was active.

For cross-platform discrepancies, obtain a fresh minimal request on the affected
platform EARLY, alongside the working control, before commissioning a speculative
repair. Verify actual provider calls in that platform's session, not the model's
self-reported identity or pasted old status. Historical 429s establish rejected
requests—not present provider unavailability. A primary-restoration log followed
by another rejection is not permanent fallback pinning. Compare session overrides,
cached agents and credential selection; a healthy current key plus an invalid old
entry does not prove which key caused the historical failure.

John expects the current discrepancy to be investigated, not dismissed by repeating
an old quota error. If an exact-platform retry succeeds without intervention,
report verified recovery, never a fix you made or proof of recurrence prevention.
When he explicitly asks to prevent recurrence, that successful retry does not cancel
the repair: continue a reproduced lifecycle defect through the scoped regression,
review and real publication handoff, keeping release approval separate. Do not
promise that provider errors can never recur; state the specific failure class
covered by the regression. A `primary restored` log also does not prove fresh auth:
inspect whether restoration reloads a stale same-provider credential pool.
Keep any remaining delegated investigation explicitly pending or cancelled; a
passed smoke check does not finish a worker, and cancelling a plan item does not
cancel its process. Do not deploy speculative hardening as an established incident
repair. See `references/cross-platform-provider-recovery.md` for the evidence ladder,
secret-safe quota checks and candidate-versus-incident proof.

When John explicitly requests enforcement, deployment and Git publication, carry
the authorized task through source, tests, independent review, publication,
installation, scoped activation and runtime proof. Config repair or an unfinished
background implementation is only partial progress. A checkpoint must retain the
remaining release work and resume on the matching worker result; it is not the
requested deliverable. A later skill-review-only request does not authorize
continuing production operations during that review turn.

Before publishing an async-ingress repair, run the existing event-loop/DB-offload guards as well as behavioral routing tests. A synchronous-looking topic normalizer may query persisted state and already have an `asyncio.to_thread` contract; preserve that contract when adding a new pre-command call site. Audit new activity-clock writes too—correct expiry logic does not prove that persistence is safe on the event loop. Run these cheap architectural guards early rather than discovering the violation only after a long broad run or publication. See `references/persisted-inactivity-recovery.md` for the offload pattern and verification sequence.

For early-return command activity, resolve the canonical session/topic key BEFORE recording the user clock; later agent-turn normalization cannot repair a `/help` that already returned. Keep a separate normalized activity key when raw keys intentionally own prompt/approval or running-guard state; do not globally replace routing keys or record on both raw and canonical sessions. Prove the real dispatcher refreshes only the recovered topic at 23h and preserves its override on a 25h request (2h inactivity). Characterize pending recovery superseded by selecting the SAME persisted override, including reconstruction; this may already pass and must not be labelled behavioral RED.

For session-only overrides or inactivity/fallback recovery, inspect the real inbound → routing → busy-slot → rehydration → cached-agent flow before coding. Persist actual authenticated user activity separately from generic session updates, compare the prior clock before advancing it, and test first-ever commands as well as reconstructed stores. Detecting expiry while busy must not interrupt a turn or lose the pending reset across restart; consume it only at a proven safe boundary. Typed and interactive selections must share the intended persistence policy, while explicit permanent settings and automatic fallback remain distinct. Define legacy-clock migration explicitly: never silently grant an unknown-age override another full inactivity window. Test that an explicit new temporary selection supersedes older pending recovery, so the next ordinary request does not immediately erase the user's fresh choice. Prove serialization through the real temporary database as well as any JSON fallback; mocked persistence alone is insufficient.

John's exact sibling-worktree/base-HEAD request overrides a generic remote-main workflow; never edit the dirty installed checkout or treat parent-owned release as worker authorization. Keep an incremental RED/GREEN ledger and reserve tool budget for docs, final tests, diff review and hashes. A missing-method failure is scaffolding RED; exercise the real dispatcher and cache consumer before claiming behavioral recovery. Tests that were green before the last patch do not verify that patch. See `references/persisted-inactivity-recovery.md` for clock provenance, queued/internal-event and missing-entry pitfalls, the restart/boundary test matrix and incomplete-candidate closeout.

## Publication Is the Deliverable, Not a Background Launch

When John says “Didn’t get any PR” or “Ready yet?”, he is asking for the actual review handoff, not another summary of green local checks. A running Coder process, a reviewed diff, or a prepared PR body is not a published PR. Keep the task open through commit → push → PR creation → live head/reviewer verification; distinguish pending hosted CI from unpublished work. Once the required checks and matching independent review have passed, the authorized owner should finish publication rather than produce repeated “only publication remains” checkpoints. Do not call work ready for review without the direct PR URL and verified reviewer assignment.

For named-profile background work, define the publication postcondition, exact report location and scope in the initial handoff. On completion, verify the artifact actually exists and read back GitHub state; exit code zero alone proves neither completion nor publication. If the report is elsewhere, inspect the returned log and actual artifact before deciding whether work failed. While the owner is active, diagnose a stalled phase without starting a competing editor/publisher. If publication is genuinely blocked, name the concrete blocker and preserved candidate—not merely “still running.” A later skill-library-only request pauses operational continuation; it does not authorize finishing the pending PR during that turn.

When explaining a stale convergence alert, distinguish a missed runtime mismatch from incomplete receipt/candidate closeout. Recompute declared hashes and inspect historical records before attributing an omission. Preserve original build provenance and add fresh, bounded observations; never rewrite an old build as if it were built from current main. Do not convert approval of a quoted verification-only handoff into merge/deploy permission.

See `references/publication-delivery-and-aging-fixtures.md` for async-owner closeout, artifact-location recovery, relative-date fixture repairs and offline loopback verification.

## Reporting Style for John

John expects acknowledgment of each substantive step and visibility into where the
whole task stands—not silence until a final notification. Before a step, name its
scope and act; after it, report the observed result, remaining work and actual
blocker. Keep updates concise and meaningful: do not substitute repeated status
messages, duplicate reviewers or redundant tests for execution. If John explicitly
says “lmk when,” suppress routine audit/delegation callbacks and notify on verified
completion or a genuine blocker; this overrides the default progress cadence.
An auxiliary audit completing does not complete implementation, merge or installation.

For multi-repository releases, distinguish tested, independently reviewed, staged,
committed, pushed, merged, installed, activated and runtime-verified states per
repository/consumer. A staged CLI is not committed; an approved companion PR does
not authorize release of another revision; a browser-free candidate does not prove
the installed profile no longer uses browser/MCP authentication. Refresh exact-head
approval and hosted gates when John says a PR is approved, execute the authorized
merge, then retain and finish the remaining commit/push/activation deliverables.
Do not resume operational work during a later memory/skill-only turn.

### Complete retirement includes the installed knowledge graph

When John says he wants no legacy anymore, removing the runtime dependency is only one acceptance layer. Do not retain obsolete workflows as linked historical examples, compatibility tutorials, or unchanged files under new names. Preserve useful scientific/domain knowledge in curated current references; remove superseded operational commands and links from active discovery. Explicit prohibitions on the retired path are fine; executable recovery recipes for it are not.

Audit source → installer → installed profile. Installers and tests may explicitly require an obsolete reference, while copy-only installers leave removed files discoverable. Add failing regression coverage for current required references and safe removal of retired managed files. Validate all updates/deletions before effects; delete only unchanged manifest-owned files, refuse local divergence and preserve unrelated/unowned knowledge. Verification must detect stale managed remnants. Never weaken divergence guards to complete cleanup.

Keep runtime transport proof, guidance cleanliness, installed convergence, consumer activation and conversational adherence separate. An authenticated CLI/Gateway test does not prove agent instructions contain no obsolete advice. Do not call the whole migration concluded while an active skill still requires a legacy workflow. When challenged, inspect the exact file and inbound links rather than defend completion using an adjacent passing check. A model check can be a prerequisite to finishing a named job, not a replacement for its deliverable.

When John asks why drift was missed, trace the failed verification contract rather than assume a file reverted: inspect historical source, installer requirements, tests, generated runtime reference catalogs and prior acceptance probes. Source/install hash equality can faithfully preserve obsolete policy. Distinguish the original miss from later installed-only learning, and file timestamps from evidence of a writer. Recurrence prevention needs executable CI coverage and an exercised enforcement boundary, not another monitoring instruction alone. Verify the complete source/installed/manifest vector, preserve unknown supporting knowledge for reviewed reconciliation, and keep native protection tested versus actually activated explicit. Prefer a scoped native read-only service boundary when it fits the real runtime, with writable learning proposals and operator installation outside it; do not add a broad core/plugin framework for this one consumer. See `references/current-only-retirement.md` for forensic attribution, manifest regressions and native protection probes.

See `references/current-only-retirement.md` for acceptance and installer regression checks. Later skill-library-only requests pause operational continuation; background results do not authorize publication, installation or restart during that turn.

Before an authentication/transport retirement, inventory the full active recovery
surface—not only the integration's main import skill. Search installed standalone
recovery skills, linked references, wrappers, profile registrations, scheduled jobs
and service dependencies for executable legacy advice. Classify mentions as active
instructions versus explicit retirement/history; a correctly updated import skill
does not neutralize another discoverable skill that still recommends the old login.
Resolve canonical ownership and include required guidance repairs in the reviewed
release scope before disabling the old service. Discover whether units are system
or user scoped before interpreting inactive/not-found results. Prepare any needed
consumer restart approvals early; an installed configuration is not activated
in-memory state. A timed-out restart approval pauses the scoped workflow: do not
retry through systemctl, another tool or a wrapper, and do not continue cleanup
side effects while describing the whole migration as complete.

See `references/release-progress-and-wheel-isolation.md` for stepwise handoffs,
background ownership checks, artifact-isolated Python verification, full recovery-
surface inventory and approval-blocked retirement proof.

Final updates should be concise but complete:

- State what changed.
- State what verification ran and the result.
- State any unresolved blocker or risk.
- Distinguish the target record from historical comparison/retrieval candidates.
  Attach explicit dates/IDs to related records; multiple candidates are not
  multiple activities or writes on the target date. If John questions a count,
  verify the original source and canonical store before explaining it away.
- Skip padded explanations and corporate reassurance.
- If something is bad, say so directly and say what to do about it.

Good shape:

```text
Done.

Changed:
- ...

Verified:
- pnpm typecheck: passed
- pnpm build: passed

Notes:
- ...
```

## Common Pitfalls

1. Stopping at a plan when the user asked for execution. If tools can do it, do it.
2. Reporting plausible results instead of actual command output. Never fake it.
3. Treating UX as subjective fluff. For John, UX details are engineering details.
4. Forgetting that the VM is a VM, not Docker. Avoid container assumptions unless the project itself uses containers.
5. Asking for clarification when a reasonable local default exists. Inspect first.
6. Over-documenting simple fixes. John wants respect and blunt usefulness, not a lecture.
7. Treating a reverse-proxy `502` as a proxy failure before probing the local upstream and its dependency chain. For systemd-managed apps that depend on local PostgreSQL, follow `references/systemd-dependent-webapp-outage.md`; it covers stale `postmaster.pid`/socket locks, PID reuse fooling `pg_ctl status`, dependency recovery, and local-then-public verification.
8. Recovering one app after reboot while leaving sibling production services untested. Systemd does not automatically retry every dependent unit after a provider recovers. For an ordered, testable boot validator with safe recovery and local/public probe semantics, follow `references/reboot-service-validation.md`.
9. Re-asking permission to wire a verified capability into its obvious consumer. Propose the integration once; if John's reply signals the answer was obvious ("of course", "should use this"), that IS the directive — integrate immediately. Repeated "want me to wire it?" turns turn a finished feature into an unshipped one. (Learned 2026-09-20: TypeSafe note-intelligence sat parked through two confirmation asks before John said "of course".)
10. Wrapper `env-profiles/*.env` files are invisible until something loads them. The known-good pattern (iptvchannels): systemd `EnvironmentFile=<wrapper>/env-profiles/prod.env` on the service unit or a versioned drop-in in the repo, plus scripts that explicitly `source ../env-profiles/{local,prod}.env`. A credentials README in env-profiles with no loader wiring is a defect, and John reviews for it. systemd EnvironmentFile syntax is `KEY=value` (no shell `export` lines), files stay mode 0600, a non-secret `.env.example` lives in the repo, and the real env files stay outside Git. Prove credential propagation from the actual runtime process (e.g. `/proc/<PID>/environ`), never from a shell assumption. (Learned 2026-09-27: John rejected the music-preferences PR until this wiring was real.)
11. Confusing a temporary trial with a settled production release. John's production rule is: submit verified source through a PR (or an explicitly authorized direct-main change), wait until the change is actually in remote main, synchronize the clean canonical main checkout, THEN rebuild/install/restart production and verify runtime convergence. An open PR, local-main-only commit, staged patch, installed plugin, or green test is not a production release. Before writing build output, check whether the script targets live srv/. Prefer separate development ports/artifacts. An unmerged trial in the real service requires John's explicit temporary-trial authorization; record its scope and do not leave it silently promoted to settled production. "Try it" alone is not a general production deployment exemption. Preserve approval gates: generic policy correction/audit permission does not authorize merging unrelated work or restarting profile gateways. After an approved merge, rebuild and compare installed artifacts (wheel, skill, plugin, drop-in) against verified remote main before declaring done.
12. Fighting a merged PR's frozen head. When `gh pr view --json state` returns `"state":"MERGED"` and the head SHA doesn't match the branch tip you pushed, STOP. Merged PRs are immutable on GitHub — no amount of patching, force-pushing, or API calls will update the head. The fix is a NEW PR from a fresh branch. Always check `.state` first before spending turns on head-sync diagnostics.
13. Terminal corruption from compaction ghosts. When every `terminal()` call replays garbled bash eval errors (`eval: line N: syntax error near unexpected token`) quoting stale commands from earlier turns, the shell eval buffer is poisoned. Signal: the same errors appear even for trivial commands like `date`. No amount of retries fixes it — just tell the user to `/new`. Write a recovery report to `/home/john/.hermes/reports/session-YYYY-MM-DD-recovery.md` so the next session has context. See `references/terminal-corruption-recovery.md` for the diagnostic signature and recovery workflow.

## Database-backed Workspace Hygiene

When an agent leaves loose JSON, SQL, SQLite, or one-off scripts in a workspace, do not blindly classify everything as disposable—or assume a file is canonical merely because it contains valid data.

1. Identify the application's real persistence layer from live configuration and project code. A stray local `.db` file may be accidental when the app actually uses PostgreSQL or another service.
2. Classify workspace artifacts before deleting:
   - **Canonical project input:** referenced by scripts/docs, such as a seed file consumed by a package script.
   - **Intermediate transport:** staged API/MCP payload used only to complete an import.
   - **Draft output:** versioned or relative-name files such as `today-*`, `yesterday-*`, `v2`, and `v3`.
   - **One-off tooling:** temporary scripts and ad hoc verification files.
3. For drafts or staged imports, query the canonical datastore and compare the relevant record fields—not merely the date or filename. Confirm the imported external ID and final structured row before cleanup.
4. After verification, remove superseded drafts, staging files, empty accidental DBs and one-off helpers; preserve referenced inputs.
5. Keep active scratch work in project/system temp directories, named with stable record IDs, not `today`.
6. Before completion, inspect workspace/temp/Git status and remove confusing debris.
7. Keep resumable blocked work in temp; report its path and remove it after resuming.

For native ABI/migration repairs see [dependency repair](references/native-bundler-dependency-repair.md). Create reports early; finish instructions before final gates; hash intended untracked files too.

This pattern avoids both failure modes: deleting the real source of truth and leaving a fake second source of truth lying around like a trap for the next agent.

## Verification Checklist

- [ ] Live repo state inspected before edits.
- [ ] Existing scripts/framework conventions used.
- [ ] Canonical datastore/input files distinguished from temporary workspace artifacts.
- [ ] Completed imports or structured writes queried back before their scratch files were removed.
- [ ] Workspace root, project temp directory, and Git status checked for leftover artifacts.
- [ ] Code changes are targeted and consistent with project style.
- [ ] Tests/typecheck/lint/build/dev-server smoke checks run as appropriate.
- [ ] UI changes considered accessibility, responsive behavior, and interaction states.
- [ ] MCP changes exercise a real tool/resource/prompt when possible.
- [ ] Final answer includes actual verification results and any real blockers.
