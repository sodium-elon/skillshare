# GitHub MCP with existing `gh` authentication

Use this when a Hermes profile should use GitHub MCP tools in addition to `gh`, but you do not want to store a Personal Access Token directly in `config.yaml`.

## Pattern

1. Verify `gh` auth and scopes:

```bash
gh auth status
gh api user --jq '{login,id,email,name}'
```

2. Create a wrapper script outside the profile config:

```bash
mkdir -p ~/.hermes/scripts
cat > ~/.hermes/scripts/github-mcp-server.sh <<'EOF'
#!/usr/bin/env bash
set -euo pipefail
export GITHUB_PERSONAL_ACCESS_TOKEN="$(gh auth token)"
exec npx -y @modelcontextprotocol/server-github
EOF
chmod 700 ~/.hermes/scripts/github-mcp-server.sh
```

Hermes filters environment variables for stdio MCP servers. The wrapper explicitly obtains the current token from `gh` at runtime and exports the variable expected by `@modelcontextprotocol/server-github`. This avoids hardcoding the token in `config.yaml`.

3. Add the server to the target profile:

```bash
hermes -p <profile> mcp add github --command ~/.hermes/scripts/github-mcp-server.sh
```

If the command prompts to enable discovered tools, answer `Y` (or pipe `yes Y | ...` in non-interactive automation).

4. Verify:

```bash
hermes -p <profile> mcp list
hermes -p <profile> mcp test github
```

Expected result: connection succeeds and GitHub tools such as `create_pull_request`, `list_issues`, `get_file_contents`, `get_pull_request_status`, and `merge_pull_request` are discovered.

5. Start a new profile session before expecting the tools in the model schema:

```bash
hermes -p <profile> chat
```

## Notes

- `gh` remains the best CLI surface for local PR workflow, auth, and logs.
- GitHub MCP is useful for direct repository/file/issue/PR operations from the model tool schema.
- If workflow-file edits or Actions administration fail, refresh scopes with `gh auth refresh -s workflow` only when needed.
