# Hermes Coder shared GitHub webhook pattern

This reference captures the reusable shape discovered while diagnosing a PR that reached the webhook receiver with HTTP 200 but did not wake Coder.

## Architecture

```text
GitHub repository webhook
  -> public HTTPS route
  -> shared PR notifier service
      -> signature verification
      -> delivery-ID dedupe
      -> concise `hermes send` notification
      -> event classifier
      -> durable per-PR queue
      -> supervised `hermes --profile coder ... chat -q <prompt>` run
```

Multiple repositories can point at the same receiver and secret. Repository-specific behavior should come from live GitHub state and project instructions, not duplicated polling jobs.

## Diagnostic signatures

- **HTTP 200 with no notification and no agent session:** event probably reached an ignored formatter/action branch or an early return.
- **Discord/Telegram message but no agent session:** only `hermes send` ran; that is passive delivery, not an agent handoff.
- **`ignored-actor` in logs:** classification succeeded, but `sender.login` was outside the allowed-actors set.
- **GitHub activity by the agent account but no Hermes session:** do not attribute the action to Hermes without further evidence; it may be manual or external automation.
- **Fix deployed but old PR still does nothing:** the original delivery ID is already deduplicated. The change applies to future events unless replay is intentionally arranged.

## Review-request policy

Recommended environment keys:

```env
CODER_AGENT_ENABLED=1
CODER_AGENT_ALLOWED_ACTORS=<trusted-requester-login>
CODER_GITHUB_LOGIN=<agent-reviewer-login>
CODER_AGENT_DEBOUNCE_SECONDS=10
CODER_AGENT_TIMEOUT_SECONDS=3600
```

Classifier contract:

```python
if event == "pull_request" and payload.get("action") == "review_requested":
    reviewer = payload.get("requested_reviewer") or {}
    if reviewer.get("login", "").lower() == configured_coder_login.lower():
        return "review_request"
return None
```

The review-request prompt must require a live diff/check review and submission under the agent identity, while explicitly forbidding merge/deploy. Approval-trigger and feedback-trigger instructions belong in separate branches.

## Side-effect-free synthetic probe

Use a temporary receiver instance rather than replaying production GitHub deliveries:

1. Bind an unused loopback port.
2. Set a test webhook secret and temporary data directory.
3. Set `CODER_AGENT_ENABLED=0`.
4. Point `HERMES_BIN` at a fake executable that records argv and stdin to a temporary JSONL file.
5. Construct a compact JSON payload with:
   - `action: review_requested`
   - `repository.full_name`
   - `sender.login`
   - `pull_request.number/title/html_url`
   - `requested_reviewer.login`
6. Compute `sha256=` + HMAC-SHA256 over the exact request bytes.
7. POST with `X-GitHub-Event: pull_request`, a unique `X-GitHub-Delivery`, and `X-Hub-Signature-256`.
8. Assert HTTP 200 and that the recorder received:

```text
send --to <configured-target>
```

with repository, PR number, requested reviewer, requester, and URL in stdin.

Unit tests separately verify the autonomous classifier and prompt branch. This split validates the HTTP/notification seam without launching a real agent or sending completion messages.

## Deployment checks

```text
full test suite passes
receiver service active
local /health returns 200
public /health returns 200
repository hook active
pull_request included in hook events
last_response.code == 200
production-config classifier == review_request
review prompt contains review/submission instruction
review prompt excludes merge/deploy workflow
```

Preserve unrelated dirty files by staging explicit paths only.
