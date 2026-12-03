# Autonomous GitHub Safety Boundaries

Use this reference when an autonomous coding profile can comment, push, merge, or deploy from GitHub events. It captures a reusable failure pattern where behavioral instructions were treated as if they were authorization controls.

## Failure pattern

A feedback-only webhook can become a privileged incident when several weak boundaries align:

1. The live service is older than the reviewed source and still launches one detached agent per delivery.
2. The agent's own GitHub replies are accepted as new autonomous triggers.
3. Several umbrella-review, inline-comment, and issue-comment deliveries target the same PR.
4. Every run receives both feedback and merge/deploy workflow context.
5. One model ignores `reviewDecision == null` and calls a merge-capable tool anyway.
6. GitHub has no branch protection/ruleset requiring the human's approval, so the API accepts the merge.

The resulting symptoms can include recursive comments, many concurrent agent logs, duplicated builds/deploys, extreme memory use, OOM restart, and a merge attributed to the agent account despite zero approving reviews.

## Read-only incident audit

Establish facts from live sources before editing anything:

- GitHub PR metadata: opened-by identity, `merged_at`, merge commit, head/base, current `reviewDecision`.
- Reviews endpoint: every reviewer, state, and submission timestamp.
- Issue timeline endpoint: authoritative `merged`/`closed` actor and timestamp.
- Agent dispatch logs: event type, classified action, triggering actor, delivery ID, and count of runs for the same PR.
- Agent run log: whether it queried approval state before invoking merge/build/restart paths.
- Running service: PID, active-since timestamp, environment allowlist, enabled flag, debounce/timeout values, and whether its loaded code predates the reviewed source.
- GitHub enforcement: branch protection, rulesets, CODEOWNERS, required approving-review count, stale-review dismissal, latest-push approval, and bypass permissions.
- Process state: remaining privileged agent children and resource usage.

Do not infer an approval from a merge. The reviews endpoint and timeline are the source of truth.

## Immediate containment

Choose the least disruptive control that actually stops privileged behavior:

1. If detached agents are still running, stop/terminate them under explicit authorization while preserving logs.
2. Switch the dispatcher to notification-only (`*_AGENT_ENABLED=0`) or stop the autonomous service if safety is uncertain.
3. Reject agent-authored events at dispatch. Human visibility notifications may still be delivered.
4. Do not rely on a committed fix until the running service has loaded it. Verify a new PID/environment/version after any authorized reload.
5. Preserve queue/in-flight state for reconciliation; do not blindly rerun crash-left work because it may already have pushed, merged, or deployed.

## Hard authorization controls

Behavioral text is defense in depth, never the gate.

### GitHub repository enforcement

For a human-owned repository with an agent collaborator:

- Protect `main` (or the production branch).
- Require at least one approving review.
- Add CODEOWNERS such as `* @human-owner` and require code-owner review.
- Dismiss stale approvals after new commits.
- Require approval of the latest push when supported.
- Require status checks as appropriate.
- Block force pushes and branch deletion.
- Do not permit the agent account to bypass the rule/ruleset.
- Prefer PRs opened by the agent account; GitHub will not count an author's self-approval as an independent approval.

If private-repository branch protection is unavailable on the account plan, disable autonomous merging instead of pretending prompts are equivalent.

### Dispatcher enforcement

- Allowlist exact human actors and repositories for privileged dispatch.
- Treat `approved_pr` as valid only for a structured `pull_request_review` event with `action=submitted`, `review.state=approved`, and the designated human actor.
- Reject the agent's own comments/reviews as triggers by default.
- Do not pass approval/deploy skills to feedback-only runs.
- Queue by semantic resource key (`owner/repo#PR`), coalesce bursts, and hold an OS-level lock through the full supervised child lifetime.
- Keep feedback and approval workflows as separate deterministic action kinds.

### Capability separation

Where possible, split credentials or execution services so feedback workers cannot invoke merge/deploy operations. If platform scopes cannot distinguish push from merge, repository protection is mandatory. Tool descriptions, skill text, and model self-restraint are insufficient capability controls.

## Verification matrix

Before re-enabling autonomy, prove all of the following:

- Agent-authored comment webhook → notification allowed, autonomous dispatch rejected.
- Human feedback webhook → one serialized feedback batch, no merge/deploy skill loaded.
- Human approval webhook → approved action only when the live review is by the designated human.
- Feedback agent attempts merge without approval → GitHub rejects it.
- Agent attempts to approve its own PR → approval does not satisfy the protected-branch requirement.
- New push after approval → stale approval is dismissed or latest-push approval is required.
- Multiple review-comment deliveries → one active agent and at most one trailing batch.
- Service source changed but not reloaded → audit reports the old live PID/version rather than claiming the fix is active.
- Crash after possible side effect → `reconciliation_required`, no automatic rerun.

## Identity note

Audit commit author, API actor, ambient `gh`, Git credential helper, gateway environment, and MCP wrapper separately. A commit can map to the intended account while PR creation or merge calls use another credential. Pin each autonomous profile to its own credential; never let an MCP wrapper inherit an unrelated global `gh auth switch`.
