# Credential-aware specialist retrieval

## Trigger

A specialist reports missing credentials, an unavailable retired integration, or an inability to retrieve data while an operator's configured client succeeds. The user identifies the failure as recent or asks to prevent recurrence.

## Investigate the failing consumer early

1. Preserve the user's exact error and freshness claim. Ask which channel/bot supplied it early if that changes the source to inspect. A quiet journal or old rows in one database do not invalidate a recent user-visible reply.
2. Identify the target profile, bot/account, owning process and actual transcript/log source. Scope absence to the inspected source/window. Do not spend repeated broad history queries trying to disprove the user's report.
3. Inspect the supported application handler and credential-loading contract: explicit external env-file, precedence, supported aliases, executable and cache path. A variable absent from the operator shell or profile-local dotenv is not proof it is absent from the configured consumer.
4. Compare the actual failing invocation with the working configured path when the trace is available. A working control establishes availability, not which mistake the failed turn made. If attribution is unavailable, say so rather than asserting that the specialist omitted a flag.
5. Use one bounded authenticated read-only probe and, where needed, an exact-scope retrieval. Do not copy credentials into another profile, request replacement secrets, start a new login or revive a retired fallback merely because an unconfigured invocation failed. A confirmed configured-probe rejection remains a legitimate blocker.

For a backend supporting `GARMIN_TOKEN` as an alias for `GARMIN_PERSONAL_API_KEY`, testing only the newer name is an invalid missing-key diagnostic. Confirm current CLI support rather than treating these names as a universal credential contract. Follow the owning repository's current recovery instructions; historical MCP/email/browser recipes do not authorize their use after retirement.

## Exercise the specialist, not a substitute

Create a fresh diagnostic turn through the actual specialist profile, using its own tools and skills. Ask a natural capability question with an explicit date/scope and prohibit imports, preparation of write tasks, configuration changes, login, notifications and audio. Do not spoon-feed the credential path if testing autonomous discovery. A generic delegated agent with a specialist persona is not equivalent.

On a Sessions API implementation exposing these contracts, the sequence is:

- Create a uniquely titled diagnostic session with `POST /api/sessions`.
- Submit read-only input to `POST /api/sessions/{id}/chat/stream`.
- Record `run.started`, `tool.started`, `tool.completed`, `tool.failed`, `assistant.completed` and `run.completed`; verify actual schema before scripting against it.
- Inspect tool-start arguments to establish which supported path was invoked. Completion events may omit results or contain null previews. Independently inspect persisted tool messages or the supported session-message endpoint, checking successful exit plus the actual requested identity/date in returned data.
- Authenticate privately. Never print API keys, bearer caches or credential-file contents. Redact secrets by secret-bearing field classification; indiscriminately replacing every dotenv value also removes nonsecret executable/cache paths needed for diagnosis.
- Bound the probe and distinguish timeout/incomplete execution from a successful result. Do not poll Telegram updates or send unsolicited channel messages merely to obtain stronger-looking proof.

An API-profile turn is not a Telegram transport retest. A successful baseline turn is not evidence that an unreleased candidate was activated. Authentication, retrieval, persistence and physical delivery are distinct claims.

## Prevent the demonstrated failure class

Put the credential-aware retrieval contract near the top of the main specialist skill and cover read-only lookups, not only import/recovery branches. Point to one owned detailed recovery recipe rather than duplicating operational procedures in channel prompts.

Use source-contract RED/GREEN tests for required doctrine and consumer/subprocess tests for actual env-file propagation where code changes are warranted. Phrase-matching guidance tests are not mechanical enforcement or proof of universal model compliance. Do not invent a code defect from a control that succeeds.

Maintain separate states for implemented, tested, independently reviewed, published, approved, installed and channel-verified. Reserve time for a real PR/reviewer handoff instead of repeated 'review still running' summaries. If review is outstanding, report the checkpoint accurately; do not imply publication or deployment occurred. A later skill-library-only request pauses operational continuation, including continuation triggered by a background review callback.
