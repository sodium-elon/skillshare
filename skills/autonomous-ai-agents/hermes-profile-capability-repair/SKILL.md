---
name: hermes-profile-capability-repair
description: Diagnose and repair specialized Hermes profiles when an agent has the right tools/skills somewhere but fails to use them autonomously; patch profile instructions, profile-local skills, underlying automation, and verify the target profile behavior.
metadata:
  targets:
    - hermes
---

# Hermes Profile Capability Repair

Use this when a specialized Hermes profile or agent gets stuck because it cannot discover, load, or operationalize an available capability: email checking, MCP re-auth, project-specific workflows, gateway instructions, profile-local skills, or tool access.

This is for class-level repair of agent capability, not for one-off app debugging.

## Workflow

1. Identify the target profile, not just the current/default profile.
   - Profile roots usually live under `~/.hermes/profiles/<profile>/`.
   - Inspect profile-local `SOUL.md`, `config.yaml`, `skills/`, plugins, MCP config, and the project cwd referenced by the profile.
   - Do not assume a globally available skill/tool is visible, loaded, or operational for the target profile.

2. Separate four failure classes.
   - Capability missing: the CLI/tool/skill is not installed or unavailable to the target profile.
   - Capability present but not instructed: the profile has the skill/tool, but its persona/gateway/task instructions never tell it to use the capability in the relevant workflow.
   - Underlying automation gap: the profile knows what to do, but the underlying script/app still prompts the human or lacks machine-readable integration.
   - Credential pool exhaustion: the profile has the right provider and key configured, but its own per-profile `auth.json` has marked the credential as `exhausted` after a 429/401, blocking all calls even though the key works fine in other profiles. See `references/credential-pool-exhaustion.md` for the diagnostic recipe.

3. Patch all layers that matter, at their owning source.
   - Persona belongs only in `SOUL.md`; do not put operational workflows there or duplicate persona in platform prompts.
   - Gateway/channel/task configuration: change narrowly scoped routing or capability settings only when evidence identifies that boundary. Do not duplicate domain procedures in transport prompts.
   - Canonical skill: update the owning repository's skill and supporting references, not only a profile-local installed snapshot. Preserve proposed learning before reconciling divergent files.
   - Underlying project automation: patch code/scripts so the workflow can actually run without the user, not merely explain what should happen.
   - Excess capability is also a failure class: when routine specialist work turns into unsolicited coding, scheduling or service repair, reduce unrelated tool/skill exposure while retaining legitimate domain operations. See the source-owned policy pattern below.

4. Prefer exact blocker reporting over vague blocking.
   - If a credential/security boundary prevents autonomy, the agent must say which boundary failed and what credential/config is needed.
   - Redact secrets as `[REDACTED]`.
   - Never fabricate data to cover a failed integration.

5. Verify the repair with real execution.
   - Run syntax/type/build checks for modified projects.
   - Parse modified YAML/TOML/JSON configs.
   - Search/read back the modified profile files to confirm the new instructions exist.
   - If live verification requires denied credentials or user-blocked access, report that boundary explicitly and stop; do not retry around a denial.

## Example pattern: MCP re-auth with email verification

When a profile uses an MCP server that returns `401 session invalid/expired` and the service sends email verification codes:

1. Treat the error as session recovery, not missing data.
2. Ensure the profile has an email skill/tool such as Himalaya.
3. Patch the MCP login automation to read the verification code via the email CLI before falling back to interactive input.
4. Patch the profile-local workflow skill so the agent knows to try email-based recovery before blocking the user.
5. Patch profile/gateway instructions so channel-triggered requests follow the same path.
6. Verify build/typecheck and config integrity.

## Example pattern: Credential pool exhaustion (per-profile auth lock)

When a profile gets `401` or `429` errors but the same provider/key works in other profiles:

1. Check the profile's own `auth.json` at `~/.hermes/profiles/<profile>/auth.json` — each profile has its own credential pool state.
2. Look for `last_status: exhausted` or `last_error_code: 429/401` on the relevant provider entry.
3. Compare with the default profile's `~/.hermes/auth.json` — the same key fingerprint may show `last_status: ok` there.
4. Reset the exhausted credential: `hermes --profile <profile> auth reset <provider>`
5. Verify: `hermes --profile <profile> auth list` should show the provider cleared.
6. If the underlying error is a real account issue (insufficient balance, expired plan), the reset won't help — test the key directly against the provider API to distinguish credential-pool-lock from a real provider-side block.

See `references/credential-pool-exhaustion.md` for the full diagnostic recipe from a real case.

## Diagnostic pattern: stale message provenance blocks an authorized domain action

When user consent is clear but the specialist's supported writer rejects a stale or unlinked message reference, repair provenance rather than asking for consent again. Preserve exact task scope and never fabricate a receipt, edit authorization state or bypass the importer.

- Trace transport event → task-local context → constructed subprocess environment → actual shell/CLI output. A correct environment dictionary does not prove correct execution: a persistent shell snapshot can overwrite the current turn's value after process creation.
- Build the RED test with two distinct turns on the **same terminal instance**, then verify cleared, unbound, never-engaged and concurrent context, shell quoting, normal export persistence and exit semantics.
- Compare broad-suite failures using identical baseline/candidate collection and ordering; isolate proven inherited test-environment contamination only in the test process. Do not equate collected tests, scoped passes or interrupted runs with a passing full suite.
- Freeze one candidate for review. A review dispatch is not approval; avoid redundant overlapping reviewers and repeated unchanged test runs while waiting. Keep John's handoff completion/blocker-focused and reserve time for verified publication.
- Read back reviewer assignment and publication identities. An empty reviewer list after a successful CLI call needs explicit API diagnosis; a PR mention is not assignment, notification receipt or release approval. Do not silently change repository access.
- Keep source repair, human signoff, installation, scoped reload and genuine channel receipt proof distinct. Only then recover the exact already-authorized domain action through its supported handler.

Reproduction, regression matrix, baseline discipline and provenance-preserving publication fallback: `references/current-message-provenance-and-shell-snapshots.md`.

## Diagnostic pattern: Context disappears between gateway replies

When a profile repeatedly asks for context it had one reply ago, treat this as a persistence investigation before blaming the model:

1. Correlate the exact inbound message with gateway logs and compression splits.
2. Compare the routing index with canonical `state.db` session/message rows.
3. Look for zero-message compression children, failed summary routing, and `append_message` errors.
4. Check upstream version skew before attempting a local compression patch; context fixes often have coupled prerequisites.
5. Run SQLite integrity checks and rebuild FTS indexes from canonical messages when corruption is reported.
6. Live-probe the resolved auxiliary compression client instead of trusting configuration.
7. Preserve dirty source changes, update safely, run focused regression tests, and restart only the explicitly authorized profile.
8. Verify the new PID, platform connection, session route, database integrity, and that unaffected gateway PIDs did not change.

The full SQL repair, selective-update procedure, auxiliary probe, and verification checklist are in `references/gateway-context-persistence-repair.md`.

## Diagnostic pattern: concurrent work across channels and webhook runs

When Discord, Telegram, CLI, webhooks, cron, or delegated agents appear to edit the same worktree, do not assume the profile is one coherent shared session. Each route may own an independent session or process.

1. Correlate channel sessions from the target profile's `state.db` using each session's latest message timestamp, then inspect `async_delegations`, `processes.json`, `/proc`, Git status, worktrees, commits, and file mtimes.
2. Distinguish stale dev/LSP processes from active coding agents. A channel can look busy while its conversational session is already stale.
3. Trace one-shot `hermes --profile ... chat -q` processes back to their dispatcher prompts. Multiple GitHub delivery UUIDs can represent one logical PR review; delivery-level dedupe is not semantic job coordination.
4. Fix the dispatcher, not the persona: one supervised service-owned coordinator, durable semantic-key queue, nonblocking per-key file lock, burst coalescing, trailing batches, truthful status, failure retention, and deterministic completion markers.
   - Failed in-flight claims stay inert even if newer events queue; only an explicit retry may combine and rerun them.
   - A dead `running`/`debouncing` owner becomes `reconciliation_required`, because it may already have pushed, replied, merged, or deployed before dying. Inspect live state before retry.
   - A manual retry that cannot acquire ownership returns a nonzero temporary-failure status, never false success.
   - Validate each discovered key and catch errors per key plus around the outer sweep so malformed state cannot kill the sole coordinator.
   - Bind the HTTP server before starting privileged work. Handle SIGTERM/SIGINT, terminate and reap the bounded Hermes process group, stop the non-daemon coordinator, then release ownership and close the server.
   - Track Telegram completion as `pending`, `sending`, `sent`, or `uncertain`; never mark a failed delivery as sent or blindly duplicate an ambiguous send.
5. Treat webhook/GitHub text as untrusted data. Permit privileged automation only from allowlisted actors, omit bodies from the privileged prompt, and require live-source inspection.
6. Prove the repair with real multiprocess contention, failed-claim inertia under newer events, truthful busy retry, invalid-key isolation, bind-before-start lifecycle, crash reconciliation, process-group cancellation/reap, Telegram delivery-state tests, full suite, alternate-port health plus graceful SIGTERM smoke, and independent immutable-diff review.
7. Separate commit/push authorization from service-restart authorization. A source patch is not live until its owning service reloads; never imply otherwise.

Full evidence queries, invariants, regression matrix, and deployment boundary: `references/multi-channel-worktree-concurrency.md`.

## Diagnostic pattern: Persona/voice divergence across platforms

When a profile's persona (tone, style, identity) feels right on one platform (e.g., Discord) but wrong on another (e.g., Telegram):

1. Verify SOUL.md loads for both platforms.
   - SOUL.md is platform-agnostic and always injected when present in the profile root.
   - Quick check via Python: set `HERMES_HOME` to the profile root and call `load_soul_md()` from `agent.prompt_builder` — should return the full character count.

2. Compare the stored system prompts from the session database.
   - Each platform has its own sessions in `~/.hermes/profiles/<profile>/state.db`.
   - Query: `SELECT system_prompt FROM sessions WHERE source='telegram' ORDER BY rowid DESC LIMIT 1` and the same for `source='discord'`.
   - Diff the two — if SOUL.md content is identical in both, the persona IS loaded globally. The divergence is elsewhere.

3. Check platform-level prompts for conflicting persona overrides.
   - `telegram.prompt` and `discord.channel_prompts` can be injected after SOUL.md, closer to the conversation, and can dilute or override the shared persona.
   - For John, SOUL.md is the single persona authority. Remove or narrow platform-specific tone/identity instructions rather than copying voice reinforcement into every channel.
   - Keep only genuinely platform-specific routing/format constraints there; operational methods belong in canonical skills. Compare the resulting injected prompts to verify that neither platform shadows SOUL.md.

4. If persona itself needs changing, edit SOUL.md once with authorization. If only one platform diverges while the same SOUL.md is loaded, repair the conflicting platform override rather than duplicating or rewriting the shared persona.

## Failure pattern: runaway outer-loop retries on structured assistant content

When a gateway turn burns API calls while repeatedly logging `TypeError: expected string or bytes-like object, got 'list'` from `strip_think_blocks` / `_interim_assistant_visible_text`:

1. Treat it as a deterministic framework exception loop, not model indecision or repeated tool use.
2. Inspect the live journal and session counters; a rapidly increasing `API call #N` with the same stack trace confirms the loop.
3. Stop only the explicitly authorized affected profile through the supported service-control path. If a gateway/service-control guard blocks the command, respect that denial: do not hide it in a script, rephrase it or use another tool to route around it. Keep activation pending and request a supported approval path or an external scoped operation.
4. Add a RED regression test using list-shaped Responses content (`output_text`, `text`, and non-text parts).
5. Normalize through `agent.message_content.flatten_message_text()` before regex/string processing; do not invent a second content flattener.
6. Run the exact regression plus think-scrubber/thinking persistence tests, restart the affected profile, and verify a new PID, platform socket, and database integrity.

## Failure pattern: missing aux key → runaway retry loop kills the turn before the side effect

When a profile reports "I said yes / approved it, but the action never happened",
and the turn died inside a retry loop instead of reaching the side-effect call,
the trigger is often a shared root `.env` key that the profile's web backend
needs but the profile-local `.env` lacks (e.g. `BRAVE_SEARCH_API_KEY` for a
`web.backend: brave-free` profile; same class as the HASS_TOKEN gap).

1. The model's research/verification step (`web_search`) fails every call with
   `<KEY> is not set`, and the model re-issues the IDENTICAL search — the loop
   runs to `max_turns`/`max_iterations`, so the real action (a
   `play_alexa_media` dispatch, a write, a POST) is NEVER reached. The user's
   verbal "yes" was not the problem; the turn died upstream of the action.
2. Signature in the profile's `agent.log`: hundreds of `API call #N` with `Tool
   web_search returned error ... <KEY> is not set`, a climbing
   `repeated_exact_failure_warning` counter, and the turn ending
   `reason=max_iterations_reached(N/N)` — with NO line for the intended action.
3. Root cause is the standard "profile does NOT inherit `~/.hermes/.env`" rule:
   the key exists in the default profile's `.env` but not
   `~/.hermes/profiles/<p>/.env`. Confirm by grepping key NAMES only
   (`grep -c BRAVE_SEARCH_API_KEY .../.env`) across root and sibling profiles,
   never printing values.
4. Fix: copy the value into the profile `.env` (Python file I/O, per the
   secret-redaction pitfall), restart ONLY that explicitly authorized profile's
   gateway, verify a fresh PID and clean startup.

Optional hardening: the reason the loop runs to completion is that the profile's
`tool_loop_guardrails.hard_stop_enabled` is usually `false`. Enabling it makes a
dead dependency fail fast instead of burning the whole turn budget — but confirm
the profile actually wants fail-fast before flipping it, since it also changes
legitimate retry behavior.

## Failure pattern: profile-scoped API provider and stale model picker

When a provider works in the default profile but is unavailable to a specialized profile, or a newly released model is missing from the picker:

1. Inspect the target profile's own `.env`, `config.yaml`, `auth.json`, and `hermes --profile <name> status --all`. An `auth.json` entry may only reference `env:VARIABLE`; it does not prove that variable exists in the profile-local `.env`.
2. Compare credential presence by boolean/fingerprint only. Never print or copy raw secrets through conversation-visible output.
3. Probe the credential against the provider's actual `/models` endpoint. Distinguish product-specific keys and endpoints before changing catalogs; a coding-plan key may authorize a different endpoint and model ID from the public API.
4. Treat the live endpoint's model ID as authoritative. Do not infer IDs from marketing names (`K3` may be the literal wire ID `k3`, not `kimi-k3`).
5. Scope picker changes to the endpoint that supports the model. Do not add a model globally when another key class under the same Hermes provider cannot authorize it.
6. Add a regression test for both sides of the boundary: the valid endpoint sees the model, while legacy/custom endpoints do not.
7. Provision the credential into the target profile securely (atomic write, mode `0600`), then verify with a fresh profile-scoped CLI process and one minimal real model call.
8. Gateway processes load code and environment at startup. Restart only explicitly authorized profiles, verify replacement PIDs/platform sockets/database integrity, and avoid interrupting unrelated gateways.

**A profile does NOT inherit the global `~/.hermes/.env`.** Each profile runs with `HERMES_HOME=~/.hermes/profiles/<name>/`, so `load_hermes_dotenv()` reads `<profile>/.env` as its user_env — the global key file is never consulted. Consequence: `hermes --profile <name> auth list` can show a provider entry bound to `env:OPENROUTER_API_KEY` and that proves nothing about whether the value exists for that profile. Check the *profile-local* `.env` (grep name/presence only, never the value). To add a provider key a profile lacks, copy the value from the global `.env` via a Python heredoc that never prints the secret (write `OPENROUTER_API_KEY=<value>` with a re.sub on the commented line), then verify resolution by length (e.g. `len=73`), then restart the explicitly authorized service and live-probe.

**A `429 rate limit` reaching the provider is proof auth worked.** It means OpenRouter (or the provider) accepted the key and throttled it — a wrong/unknown key returns 401 instead. So when a live probe comes back 429 after you provisioned a key, the wiring is done; do NOT chase config or re-restart to "fix" a rate limit. Confirm the same 429 hits the default profile (isolates it to the account-wide key cap, not the profile), report the gate as upstream, and hand back once the cap resets. Distinguish 401 (key fault → fix config) from 429 (key valid, throttled → nothing left to fix locally).

See `references/profile-scoped-provider-and-model-catalog.md` for the condensed Kimi Coding Plan diagnostic and verification recipe.

## Failure pattern: self-serving fallback provider (fallback never saves you)

When a profile's primary model 429s/errors and the fallback "doesn't help", the
fallback is almost certainly on the SAME provider as the primary — both hit the
same exhausted credential pool, so both fail together. A fallback chain with
overlapping providers is a fake safety net.

1. Read the target profile's `config.yaml` `model:` + `fallback_providers:`.
   The trap signature: primary `gpt-6-sol` on `openai-codex`, fallback `gpt-5.5`
   on `openai-codex` (or `glm-*` on `zai` with primary on `zai`, etc.).
2. Confirm via the profile's `agent.log`: on a failed turn you'll see the primary
   429, then `Fallback activated: <primary> → <fallback>` immediately 429 on the
   SAME provider, `credential pool: no available entries (all exhausted)`, and
   finally `API call failed after 3 retries`.
3. Fix: point `fallback_providers` at a genuinely different backend (e.g. primary
   `openai-codex` → fallback `deepseek-v4-flash-0731` on `openrouter`). Verify the
   fallback provider has a key in that profile's `.env` (a profile does NOT
   inherit `~/.hermes/.env`).
4. Config is read at gateway startup — restart only the explicitly authorized
   profile's gateway and verify a fresh PID.

### Exact model policy across profiles

When John specifies a primary model and ONE fallback, implement that exact chain
for every named profile; do not append a preferred safety net or silently substitute
Flash/Chat for Pro. Resolve marketing names against the live provider catalog.
The requested policy in this session was GPT-6.1-sol via OpenAI Codex, with only
DeepSeek V4 Pro via OpenRouter for default, sportscoach, coder and music/DJ.
Treat this as a user preference, not an immutable catalog; a newer explicit request wins.

Audit `model`, `fallback_providers`, legacy fallback keys, delegation overrides,
model routes, and model-selecting environment/session overrides. Separate main
chat fallback policy from explicitly configured auxiliary vision/compression jobs;
do not remove specialized auxiliary models under the pretext of cleaning chat
fallbacks. State what was left unchanged. Clear delegation model overrides when
subagents are meant to inherit the profile model.

Config-write discipline:
- Inspect current CLI implementation before assigning structured values.
  `hermes config set fallback_providers '[...json...]'` in the examined version
  stored a quoted STRING. Verify YAML types immediately, not merely CLI success.
- For structured edits, use supported `hermes config edit` with a temporary
  executable `EDITOR` that backs up the file, parses YAML, changes only authorized
  fields, and writes native YAML. Invoke it separately for each named profile.
  This avoids direct security-sensitive file writes and preserves CLI scope.
- Numeric dotted keys can edit EXISTING list entries, but do not assume they grow
  lists or replace a scalar with a list. Read back and assert the exact final chain.
- A rejected direct config write is not an invitation to evade the guard with raw
  terminal writes; follow the tool's recommended configuration interface.
- Configuration saved, runtime reloaded, and actual model invocation verified are
  distinct milestones. Existing cached sessions may retain earlier selections.
  Restart only explicitly authorized gateways; otherwise report restart still needed.
- Check model environment overrides without dumping secrets. Provider catalog
  availability does not prove a profile has usable credentials or credit.

The native-YAML editor recipe and verification checklist are in
`references/exact-model-policy-and-structured-config.md`.

## Diagnostic pattern: channel-specific credential divergence in one gateway

When Telegram fails with quota errors while Discord works on the same provider/model, compare session overrides and runtime credential lifetimes before blaming platform adapters or resetting auth. An override may cache a token and pool object while the default path reloads current credentials each turn.

- Respect read-only scope: no auth resets, live resolver calls that can refresh/persist credentials, gateway restarts, or test caches written into source trees. `load_pool()` itself can normalize and persist auth state; do not assume its name implies a pure read.
- Trace saved routing → override rehydration → fast runtime return → agent construction/cache → recovery/primary restore. Distinguish an explicit URL supplied to the provider resolver from a URL merely carried in gateway kwargs; only the former may trigger resolver pool bypass.
- Compare credentials in memory using booleans only; never print tokens, JWT claims/account IDs, credential labels or other PII. Compare canonical and installed source and report relevant skew separately from unrelated dirty changes.
- Prove the stale-state mechanism with synthetic fixtures: hydrate an override against A, change the available provider to B, then compare overridden and default routes. Extract actual function bodies via AST when importing the application risks side effects. This verifies a mechanism, not the live gateway's heap or the precise cause of historical requests.
- Check header construction and credential rotation independently. Account headers derived from the supplied token may be perfectly consistent with the wrong/stale account; an explicit base URL does not by itself prove headers are missing.
- Regression proposals should preserve routing intent while refreshing credentials/pool membership, include same-provider primary restoration, and preserve frozen prompts/tool schemas. Keep demonstrated code defects, current disk state, and unverified live attribution clearly separated.

Code seams, the read-only reproduction method, and the regression matrix are in `references/gateway-override-credential-lifetime.md`.

## Diagnostic pattern: temporary model selection becomes permanent primary

When John reports a profile starting on fallback, distinguish automatic failover from a manual/picker override before assigning cause. Inspect the profile's actual config, first API call, fallback-activation lines, session overrides, config mtime, and the owning gateway's journal. Correlate a `switch_model` timestamp with the config write and inspect the installed command/picker persistence implementation. A logged explicit switch is not proof automatic fallback rewrote config; a timestamp does not identify who clicked or their intent.

John's policy: GPT-6.1-sol/OpenAI Codex remains primary, with only DeepSeek V4 Pro/OpenRouter as temporary fallback, unless a newer explicit instruction changes that policy. After more than 24 hours since the last user instruction, the next request must try primary first, including resumed conversations. A failed primary may engage fallback again, but neither fallback nor an ordinary temporary choice should silently redefine the permanent primary. Do not substitute Flash for Pro.

Repair the model-selection lifecycle, not persona instructions or a watchdog that repeatedly rewrites config:
- Keep canonical primary, temporary override and active fallback as separate state. Require explicit permanent intent for changing canonical primary.
- Inspect both typed `/model` and interactive picker paths; a picker may persist to profile config by default. Existing session overrides/cache may defeat a config-only repair.
- Implement the idle boundary using last user-instruction time, not tool events, assistant output, cron traffic or background activity. A restart must not renew a stale temporary override. Honor newer explicit permanent changes rather than resetting to a hardcoded historical model.
- Test before/at/after the specified boundary, resumed sessions and restart persistence, failed-primary re-fallback, canonical-config immutability, typed/picker parity, and isolation between profiles/conversations. Use a fake clock and temporary Hermes home for deterministic tests.
- Treat user correction as acceptance criteria, not merely a memory update. A saved preference is not runtime enforcement; clearly separate policy recorded, source tested, installed, restarted and live model invocation verified. Preserve scoped restart/deploy authorization.

Evidence recipe and implementation-status caveats: `references/model-selection-persistence-and-primary-retry.md`.

## Diagnostic pattern: verify skill availability separately from executable capability

When someone asks whether a named capability is available to a specialized profile across CLI, Discord, and Telegram, distinguish the **Hermes skill** from the **underlying executable**. A blocked or absent skill does not necessarily mean the executable cannot be used safely.

1. Inspect the target profile directly: `hermes --profile <name> skills list`. Report the exact named skills as enabled, disabled, or absent—never infer this from the default profile's catalog.
2. Inspect `platform_toolsets` in the target profile's `config.yaml` for `cli`, `discord`, and `telegram`. A skill can only be loaded/browsed on a platform that exposes the skills tools.
3. Where platform config and observed behavior differ, use an actual captured request/tool schema (or a fresh minimal platform turn) as the tie-breaker. Do not claim platform access merely because the gateway service is running.
4. Verify that the relevant gateway adapters are actively processing messages before claiming Discord or Telegram availability.
5. If the requested Hermes skill is absent, test the underlying CLI independently with a non-mutating command such as `<tool> --version` or an explicit, version-pinned `npx --yes <package>@<version> --version`.
6. Treat a skill-scanner block as a block on that **skill package only**. Do not bypass quarantine or copy its contents manually. If the executable is independently available, report the clean invocation and keep the two facts separate.
7. Prefer version-pinned `npx` for repeatable use. Bare `npx <package>` may resolve a local/global cache instead of the registry's current release; verify the resolved version before recommending it.

## Diagnostic pattern: specialized profile uses the wrong GitHub account

When commits show the intended author but PRs/comments appear under another account, audit identity as separate layers: repo author config, profile PAT, ambient `gh`, Git credential helper, live gateway environment, and MCP wrapper. Verify each credential through GitHub's read-only `/user` endpoint without printing tokens.

Do not trust a profile-local `.env` merely because it exists, and never let a profile MCP wrapper call ambient `gh auth token`; an unrelated global `gh auth switch` can silently change the agent's API identity. Pin the wrapper directly to the profile credential, export that credential into the target gateway with a systemd `EnvironmentFile` drop-in, restart only the authorized profile, and verify MCP, `gh`, HTTPS credentials, gateway PID/sockets, and unaffected gateways.

Full redacted audit, repair template, and verification matrix: `references/github-identity-separation.md`.

## Diagnostic pattern: dependency-aware MCP pruning

When reducing the idle footprint of a specialized profile, do not remove a heavyweight MCP server merely because its process appears idle. First prove whether another capability depends on it.

1. Inspect the target profile's live MCP inventory and map each server process to its gateway parent/cgroup. Measure the whole process chain (watchdog, package runner, server), not only the final executable.
2. Trace the suspected dependency from the actual service unit, source, token-store schema, and refresh/login code. Distinguish one-time/recovery authentication, unattended token refresh, normal API requests, and unrelated browser automation.
3. Exercise the dependent capability directly before pruning. Prefer a minimal authenticated tool call or the project's own handler over a transport-only GET. A `405 Method Not Allowed` can prove the HTTP listener exists, but not that authentication or the MCP tool contract works.
4. If the saved access token is expired, require the normal refresh path to succeed during the probe. This proves the removed MCP is not secretly needed for renewal.
5. Remove the MCP only from the explicitly authorized profile, restart only that profile's gateway, and verify:
   - the MCP inventory no longer lists it;
   - no child process from its chain remains;
   - the dependent service is active and its authenticated call still succeeds;
   - gateway PID, task count, and memory changed as expected.
6. Keep login credentials, access/refresh tokens, cookies, profile payloads, and token contents out of logs and reports. Record only metadata and success/failure.

The Garmin MCP architecture in `references/garmin-mcp-email-recovery.md` is historical, not an active recovery recipe for a consumer that retired it. Establish the current owning backend before applying any authentication workflow.

## Diagnostic pattern: specialist reports missing credentials but configured retrieval works

- Respect the user's report that a failure is recent. Old local history or a quiet journal does not disprove a fresh reply. Identify the channel/bot and actual failing source early; state absence only for the inspected source/window.
- Inspect the consumer's credential-loading contract before declaring a key missing: explicit external env-file, precedence and supported aliases. Missing shell/profile variables or a bare CLI error are not proof that the configured consumer lacks a key. Do not copy secrets, request replacement credentials or revive retired fallback services on that basis.
- A successful operator control proves current configured availability, not the specialist's historical failing command. Trace that command where possible; leave cause unverified when the evidence is absent.
- Exercise a fresh read-only turn on the actual specialist, with its own skills/tools and no import, login, configuration or delivery effects. Independently inspect actual returned tool data; streamed completion markers and the specialist's prose alone are insufficient. Keep API-profile success separate from a Telegram retest and from activation of an unreleased candidate.
- Front-load the credential-aware contract in the main specialist skill so it covers ordinary lookups, not only imports. Doctrine regressions test guidance; they do not mechanically enforce agent behavior. Keep implementation, review, publication, approval, installation and channel proof distinct, and reserve the publication handoff rather than repeatedly announcing pending review.

Read `references/credential-aware-specialist-retrieval.md` for the bounded investigation, private API/SSE probe, persisted-result evidence and prevention checklist.

## Diagnostic pattern: domain expert has static knowledge but stale personal context

When a specialized profile must combine general domain expertise with a user's evolving personal history—equipment rotation, health data, portfolios, projects, inventories, or preferences—do not solve it by stuffing everything into persona text or one static skill reference.

Use a three-layer authority model:

1. **Live structured data is personal truth.** Ownership/status, usage history, observations, symptoms, outcomes, and current totals belong in the domain database or durable structured files. Query them at answer time.
2. **A researched reference is the hypothesis layer.** Manufacturer specifications, construction, intended use, external research, and source caveats belong in a profile-local skill reference. They explain mechanisms but do not prove the user's result.
3. **The class-level skill owns the method.** It must state authority order, exact live queries, evidence tiers, comparison discipline, zero-sample handling, and drift checks.

Required behavior:

- Separate external claims, plausible mechanisms, and user-specific evidence in the answer.
- Define evidence tiers from zero samples through repeated matched comparisons; sample count alone does not remove confounding.
- Treat zero-use items as theoretical and prescribe an onboarding/observation protocol rather than a verdict.
- Detect drift by comparing the live active inventory against reference headings; research missing items before claiming a complete assessment.
- Remove stale cached claims such as “incoming” or “unused” once live history contradicts them.
- Preserve subjective or safety-critical observations in the structured observation layer; do not overwrite them during metadata cleanup.
- Record provenance and uncertainty when updating canonical numeric fields. Leave a field null when evidence does not support honest precision.
- Treat replay seeds as bootstrap/restore snapshots, not co-equal live truth. Existing domain rows should be preserved by default; destructive restore/update behavior must be explicit and separately invoked.
- After accepting a live metadata correction, synchronize the seed snapshot for clean disaster recovery, but never let a stale seed roll back accumulated totals, status, notes, or observations.
- When concurrent agents edit the same domain data, inspect row values, provenance notes, `updated_at`, file mtimes, active processes, and relevant sessions before reconciling. A value change without a matching timestamp update is an integrity smell, not proof of actor or chronology.
- Reconcile complete inventories and canonical field sets rather than patching only the first discrepancies reported; verify exact seed↔DB parity for the fields intended to match.
- Add a RED/GREEN regression proving existing live rows survive seed replay while missing rows still bootstrap.
- Verify with a fresh target-profile session that loads the skill/reference, queries live data, reports evidence tier and sample count, and refuses unsupported ranking.

The worked architecture, evidence ladder, reconciliation sequence, and verification probe are in `references/live-domain-evidence-and-reference-layer.md`.

## Diagnostic pattern: canonical skills discover correctly but installed paths are broken

Treat discovery, direct entrypoint paths, reference availability, and executable behavior as separate checks. A repo skill discovered through `external_dirs` can still tell the agent to read a missing profile `SKILL.md`, while its legacy knowledge remains profile-only.

- Inspect dirty state and preserve existing changes. Repair only the explicitly authorized repo/profile layers; do not expand a skills repair into persona, plugin or service activation work.
- Keep canonical instructions **and supporting knowledge** versioned together. Hermes rejects supporting-file symlinks that resolve outside the skill's allowed root; materialize byte-verified installed snapshots, not external reference links. Track installed hashes so unmodified managed snapshots can update while locally edited knowledge is preserved. Remove only the corresponding repo entry from the target profile's `skills.external_dirs` through supported config editing: materialized local plus external copies make bare names ambiguous. Preserve inert backups/unmanaged files and preflight replacements before partial installation.
- Test the compact installer in temporary trees using vertical RED→GREEN slices; cover idempotence, required references and preservation of divergent installed files. Verify actual target-profile discovery has exactly one entry per intended name and that loading exposes its references. Confirm local/external precedence on the installed Hermes version.
- For John, routine domain imports belong to the main domain agent through its tested CLI, not generic `delegate_task`. Preserve the original request date/item/event provenance, durable exact approval, read-back and final reply. Confirm before slower analysis when pending approval expires. No code edits, scratch scripts, tests/builds or speculative recovery merely to log an activity.
- Diagnose command failures using a fresh, bounded error with allowlisted exit/error-code/signal metadata; never retain credential-bearing original messages, causes or stdout/stderr. A process/path failure is not proof of expired auth. Probe the real read-only application path and fix only a confirmed cause; report a non-reproducing historical failure rather than changing working defaults.
- Obtain fresh verification after the final edit using each affected project's canonical runner, with a non-watch flag when appropriate. Mixed-language changes require separate suites; a TypeScript pass does not verify a Python installer. On renewed verification steering, run the requested relevant suite once and report actual assertions/exit status, without inventing a tracker fault or modifying green code. Reconcile deleted temporary paths rather than recreating them. Respect explicit no-build/restart/deploy boundaries.

### Explicit specialist forwarding and proof of parity

For John, an explicit destination such as `here is for running coach:` is a deterministic transport instruction: bypass semantic classification and forward the original request to the actual specialist profile's API. Preserve its tools, skills, credentials and separate channel history; a generic worker given a specialist prompt is not equivalent. Keep routine execution and the verified final reply with the main specialist. Domain procedures belong in its skills, not duplicated in relay/channel prompts.

Verify the owning boundary before attributing failures to misrouting: inspect the specialist's recorded session and actual tool calls. After repair, use a fresh, explicitly read-only specialist API turn to load entrypoints and supporting references and perform one safe capability probe. Independently inspect successful tool results; the agent's prose and service health alone are not proof. Do not replay a real logging request as a routing test, because it can authorize a write. Keep API forwarding, domain persistence and physical speaker delivery as separate verification claims.

Worked install, subprocess tests, live specialist proof and verification-gate recipe: `references/canonical-skill-installation-and-routine-workflows.md`.

## Diagnostic pattern: fast semantic routing without redundant agent work

John expects Jev to classify intent, select workflows and useful context, and get to the point quickly. Do not replace a slow agent loop with a blanket "do not call Jev" instruction. Keep arithmetic, exact retrieval, dates, authorization and execution in code; keep bounded semantic decisions in Jev; invoke the real domain expert for substantive explanation. Already resolved CLI commands need no redundant classification.

- Batch independently useful questions, but consume uncertainty only on applicable branches. A decisive `analyze_run` action already establishes analysis intent; an uncertain duplicate analysis Noul must not independently block it. Conversely, independent authorization and safety checks remain mandatory.
- Cover corrections of existing records separately from imports, recommendations and lookups. Missing action categories cannot be repaired by confidence thresholds; keep unknown outcomes inert until a supported path is available.
- Replay representative historic wording through the actual decision client and fixed read-only handlers. Label reconstructed wording as hypothetical, pin explicit historical dates, inspect distributions and downstream gates, and never execute the historical write during a test.
- Measure CLI startup, retrieval, network, inference and full specialist latency separately where possible. Do not present end-to-end timings as model-only speed or text/API probes as physical voice verification.
- When asked whether everything is good, separate passing tests, installed instructions, actual live decisions, stored-data verification, deployment and physical delivery. Green unit tests do not prove live semantic routing has no unnecessary escalation.

Read `references/semantic-routing-replays.md` for the replay matrix, branch-gating pitfalls, and clean verification pattern.

## Diagnostic pattern: native profile-scoped side-effect enforcement

When a specialist ignores a required skill or uses generic tools to bypass an approved dispatcher, instructions alone are not enforcement. Use native plugin registration and public pre/post tool hooks, not core overrides.

- For John, expose one supported dispatcher for the protected action; never interpret a generic playback route as permission to bypass required instructions. Scope registration and execution to the named profile, fail closed for unknown targets, and do not infer device type from room names.
- Gate actual dispatch on a validated full skill load observed through public `post_tool_call` for the host-provided session ID, with locked session state. Discover the actual observer status vocabulary from the current host; it can differ from the skill result's success field.
- Use argv subprocess dispatch without a shell and return explicit acceptance/failure. Transport acceptance does not prove audibility or another physical outcome.
- Test public hook vetoes, registered-handler gating, other-profile isolation and malformed-result failures using vertical RED→GREEN slices. Isolate host home/discovery before imports: registry exception handling may import modules that discover live plugins.
- Treat terminal/code bypass heuristics as cooperative guardrails, not an adversarial sandbox. State uncovered indirect/encoded routes honestly; stronger restrictions require explicit operator authorization.
- **Gate the args-payload scan to execution-capable tools only.** A `pre_tool_call` hook that regex-scans `json.dumps(args, default=str).lower()` to veto a protected action (searching for the dispatcher name, `play_media`, etc.) will ALSO veto *content-editing* tools — `skill_manage`, `patch`, `write_file`, `memory` — whenever the content being written legitimately mentions that keyword. Concrete case: a music-profile hook that blocks `music_playback_dispatch`-style strings also blocked the profile from editing its own `music-domain` skill (whose reference text documents those exact strings), so the agent could not self-improve and looped on "Playback must use music_playback_dispatch… first load skill_view this turn". Fix: short-circuit content-editing tools BEFORE the payload regex — `return None` for any tool whose name is not in the execution set (`terminal`/`execute_code`/`ha_call_service` plus playback-named tools) so the guard only inspects tools that can actually perform the protected action. Note the "load the skill first this turn" error is a *red herring* the model misreads as a timing requirement — the real block is content-based, so "batch a skill_view together with the edit" will NOT fix it.
- **Silent side-effect failure: diff a working turn vs a broken turn in `agent.log`.** When a protected dispatch never fired (song found but never played, action never happened), the model usually returned a plain text response instead of calling the dispatch tool — not a rejected dispatch. Locate the failing session's `Turn ended: reason=text_response` with zero dispatch/tool lines, and compare against a nearby successful session that shows `skill_view(...)` completing BEFORE the dispatch. The difference pinpoints the fragile ordering/`ready` gate (e.g. dispatch gated on a specific `skill_view` loaded in the same turn) rather than a data or routing problem.
- **Align `pre_tool_call` veto granularity with the registered handler's own readiness criteria.** A veto keyed more finely than the handler silently blocks harmless dispatches. Concrete case: the music-profile hook's `pre_tool_call` assessed `ready` from a `(session_id, turn_id)` set (skill must be loaded the *same turn*), while its own `dispatch()` handler assessed `ready` from a `session_id`-only set (loaded *once per session*). The stricter turn-scoped veto layered over the session-scoped handler caused intermittent silent non-dispatch. Fix: align both to the coarser granularity (session-scoped) — loading the guarded skill once per session satisfies both and matches the handler's own check; never let the veto out-strict the handler it protects.
- Complete and test native manifest/loadability, then run the full owning repository suite. Reserve execution budget for these finish gates rather than spending it all on repeated small edits. If interrupted, identify incomplete packaging and unrun suites explicitly.
- When asked for versioned source only, preserve dirty changes and leave profile files, commit/push, deployment and restarts untouched. Parent review/deployment is a separate authorization boundary.

Public hook contracts, result validation, isolated-test pitfalls and the verification matrix: `references/native-profile-tool-enforcement.md`.

## Diagnostic pattern: specialist initiates its own drift

For John, ordinary domain work or a lost spoken answer does not authorize coding, ingestion/configuration repair, new scheduled jobs or service maintenance. Diagnose excessive capability separately from missing capability. Keep legitimate domain execution with the main specialist; hand confirmed engineering blockers to the owning source workflow rather than inventing repairs through another tool or profile.

- Preserve learning proposals and evidence before reconciling installed/source drift. A protected-file refusal is an expected boundary, not a reason to bypass it. State whether a correction is proposed, reviewed, released or active.
- Own the tool/skill policy in versioned source. Inspect base aliases and all relevant platform/API inheritance, preserve useful domain tools, hide conflicting generic maintenance skills and stage new learning writes for review.
- Use existing supported configuration and native profile-scoped protection where sufficient; do not add a core framework or a repair cron merely to enforce a small domain policy. Cover source-owned transport guidance as well as domain skill snapshots, while keeping proposals writable.
- Prove config transformation, real Hermes tool/skill discovery, staged-not-installed learning, native startup refusal and scoped read-only targets independently. Isolate provider/network side effects during fixture discovery. Passing fixtures do not prove live capability or physical delivery.
- For review-gated work, a dispatched independent review is not approval and no PR exists until publication is verified. Verify PR author **sodium-elon** and requested reviewer/approver **johnroma** separately; do not silently change repository permissions to repair a rejected review request. Keep GitHub approval, install and scoped restart as distinct gates.
- John's handoff is an actual PR URL with verified author/reviewer, not another progress report. Reserve execution budget for publication. Publish an independently cleared repository without holding it for an unrelated repository's blockers; report the blocked remainder precisely. Do not claim GitHub sent or the user received a notification merely because a review request exists. Respect completion/blocker-only update requests instead of repeatedly announcing that final review is running.
- Finish integration and current-configuration checks before freezing the review candidate. Do not edit a shared candidate while its reviewer is reading it or start overlapping reviews of successive versions. If a late fix changes the candidate, invalidate the earlier verdict for those changes and obtain review of the exact final snapshot.
- Capability-policy convergence must preserve intentional restrictions: account for automatic MCP discovery, bare server names as well as prefixed names, narrow/empty platform selections and platform-specific skill disables. Approved legacy-template migration belongs in an explicit source-reviewed manifest, not a blanket prefix exemption.

Recipe and verification ladder: `references/source-owned-specialist-capability-policy.md`.

## Pitfalls

- Do not patch only the default profile when the broken agent runs under a specialized profile.
- Do not stop after documenting a workflow if code still waits for human input.
- Do not save raw credentials, cookies, Garmin sessions, IMAP passwords, or OAuth tokens in skills or memory.
- Do not capture transient setup failures as permanent rules. Capture the fix path and exact verification instead.
- Cross-profile edits are intentional side effects; only do them when the user explicitly asked to repair that profile.
- **Autonomous read-only lookups still need `command_allowlist` scoping.** A profile that must resolve requests without a human (a voice/DJ profile looking up a catalog, running a web search, or querying its domain-memory CLI) sits on `pending_approval` for every non-allowlisted terminal command — `approvals.mode: manual` gates plain `curl` to a catalog/search host and the domain CLI, so each request stalls on a 60s approve prompt. Fix: add tightly-scoped read-only globs to `command_allowlist` (`curl *<catalog-host>*`, `curl *<search-host>*`, `<domain-cli> *`, plus the resolver script), restart that profile's gateway, and verify a lookup completes without prompting. These are GETs against known endpoints, so narrow read-only scoping is right; do not broaden to an open `curl *`.
