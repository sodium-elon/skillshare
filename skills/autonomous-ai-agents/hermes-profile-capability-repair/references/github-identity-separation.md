# Profile-scoped GitHub identity separation

Use this when a specialized Hermes profile has its own GitHub PAT but PRs/comments are attributed to another account.

## Failure model

GitHub identity is split across independent layers:

- commit author (`git config user.name/user.email`);
- API actor (`gh`, MCP, REST calls);
- HTTPS push credential (`git credential fill` / helper);
- gateway process environment;
- MCP wrapper behavior.

A correct commit author does **not** prove the PR creator or commenter used the same account. A profile-local `.env` does **not** prove gateway tools or MCP subprocesses receive it. Wrappers that call `gh auth token` silently follow the machine-wide active account and can change identity after an unrelated `gh auth switch`.

## Redacted audit

Never print token values. For each credential source, call `GET https://api.github.com/user` and print only HTTP status plus `login`.

Check separately:

1. `gh api user --jq .login` in the ambient shell.
2. Profile `.env` token keys (`GH_TOKEN`, `GITHUB_TOKEN`) via `/user`.
3. `git credential fill` for `https://github.com`, then use the returned password only in-memory against `/user`.
4. Effective repo author config with `git config --show-origin --get user.name/user.email`.
5. The live gateway PID environment (key presence and `/user` identity only).
6. The MCP wrapper's exported `GITHUB_PERSONAL_ACCESS_TOKEN`, using a harmless fake downstream executable or a read-only MCP call.
7. Live PR creator/comment author and head-commit author through GitHub API; this distinguishes API attribution from commit metadata.

## Durable repair

1. Keep the machine-wide `gh` account free for administration if needed.
2. Make the profile's MCP wrapper read the token directly from that profile's `.env`; never call ambient `gh auth token`.
3. Export `GH_TOKEN`, `GITHUB_TOKEN`, and the MCP server's expected token variable from the same profile credential.
4. Add a systemd drop-in for the target gateway:

```ini
[Service]
EnvironmentFile=/home/<user>/.hermes/profiles/<profile>/.env
```

5. Run `systemd-analyze --user verify <gateway-service>` and syntax-check the wrapper.
6. Restart **only** the explicitly authorized profile gateway. If direct restart is blocked by gateway self-protection, execute an authorized helper from a genuinely separate process context; do not restart unrelated gateways.

`GH_TOKEN` also overrides GitHub CLI and a `gh`-backed Git credential helper, so one correctly exported profile token can align MCP, `gh`, and HTTPS pushes without changing global `gh` state.

## Verification matrix

After restart, require all of these to resolve to the intended login:

- live gateway `GH_TOKEN` via `/user`;
- live gateway `GITHUB_TOKEN` via `/user`;
- `gh api user` under the gateway environment;
- `git credential fill` under the gateway environment, then `/user`;
- MCP wrapper integration, then a real `hermes --profile <name> mcp test github`;
- target gateway active with a new PID and expected Discord/Telegram sockets;
- unrelated gateway PIDs unchanged.

Do not create a test PR or comment merely to verify identity when `/user` and credential-path probes already prove it.

## Case detail

In the Coder case, its PAT and commit author were `sodium-elon`, but global `gh` and the credential helper were `johnroma`. The MCP wrapper used `gh auth token`, so a prior global `gh auth switch -u johnroma` changed later PR creators while commits still appeared as `sodium-elon`. Pinning the wrapper and gateway environment to Coder's profile PAT restored consistent attribution while preserving global `johnroma` administration.
