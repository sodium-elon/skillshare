# Garmin MCP authentication, recovery, and browser-independence

**Historical MCP architecture only.** Current Sportscoach/AlphaRunner uses the pinned `garmin-cli` Personal API backend, the protected `alpharunner.workspace/env-profiles/local.env` file and `~/.garmin-cli/tokens`. Its canonical recovery procedure is `skills/alpharunner-garmin-run-import/references/garmin-auth-recovery-recipe.md` in released AlphaRunner source. Do not apply the MCP/password/email-MFA recovery instructions below to current Sportscoach. Check the current CLI with its explicit protected env-file path; `GARMIN_TOKEN` is a supported migration alias for `GARMIN_PERSONAL_API_KEY`, so absence of the latter alone does not prove missing credentials.

This reference records the current architecture used to verify whether a specialized Sports Coach profile can drop a resident browser MCP safely.

## Authentication boundaries

Garmin MCP has four separate phases; inspect them independently before changing profile capabilities:

1. **Explicit login/recovery**
   - A supervised Python helper uses `python-garminconnect`'s maintained Garmin widget-SSO flow.
   - Account credentials are passed only to the isolated authentication process.
   - Email MFA can be collected by the project's own IMAP listener; it is not a browser/Chrome workflow.
   - The login exchanges the Garmin service ticket for native DI OAuth tokens and verifies the Garmin profile.

2. **Durable token storage**
   - `~/.garmin-connect-mcp/garmin_tokens.json` contains only the DI access token, refresh token, and client ID.
   - Directory/file permissions must remain `0700`/`0600`.
   - Login installs tokens atomically under a filesystem lock.
   - Never print or persist token contents in a skill, report, or conversation.

3. **Unattended refresh**
   - Normal Node.js operation checks token expiry.
   - Refresh is a direct HTTPS POST to Garmin's DI OAuth token endpoint using the saved refresh token and client ID.
   - A `401` triggers one forced refresh and retry.
   - This path does not start Python, IMAP, a browser, or Chrome DevTools.

4. **Normal MCP requests**
   - The Node client calls Garmin Connect API endpoints with the DI bearer token using `fetch`.
   - The long-running HTTP MCP service needs saved tokens, not account credentials or a browser process.

## Verification before removing a browser MCP

1. Inspect the target profile's MCP list and prove which gateway owns the Chrome/watchdog/npm process chain.
2. Read the Garmin service unit and source rather than inferring an authentication dependency from the word “login.”
3. Inspect token metadata only: path, mode, owner, expected key names, and decoded expiry timestamp. Do not print values.
4. Exercise the project's minimal authenticated `check-session` handler.
5. Prefer testing with an expired access token so a successful result proves the refresh-token path works without Chrome.
6. Only then remove `chrome-devtools` from the explicitly authorized profile and restart that profile's gateway.
7. Verify the new MCP inventory, absence of Chrome children, active Garmin service, successful authenticated Garmin call, new gateway PID, and reduced memory/tasks.

## Transport caveat

A plain GET to a stateless Streamable HTTP MCP endpoint may correctly return `405 Method Not Allowed`. That proves the Express listener is alive, not that Garmin authentication or MCP tools work. Use a real MCP call or invoke the project's registered tool handler.

## Security and failure handling

- Redact Garmin credentials, MFA codes, OAuth tokens, token files, cookies, Gmail credentials, and private profile payloads.
- Treat an invalid refresh token as a real recovery boundary: run the explicit login flow or report the required credential/MFA step.
- Do not retain browser automation “just in case” once source inspection and an authenticated refresh probe prove it unrelated.
