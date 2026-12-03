# Terminal Corruption Recovery

## Diagnostic Signature

When the bash eval buffer from the `terminal` tool becomes poisoned, every call
replays garbled junk regardless of the actual command passed. The signature:

```
eval: line N: syntax error near unexpected token `newline'
eval: line N: `cd /home/john/... && git push ...'   # stale command from 30+ turns ago
```

Even `date` or `echo ok` triggers the same stale replay. The corruption crosses
turn boundaries — `/reset` within the same session won't clear it.

## Root Cause

Compaction artifacts: the context compression system re-inserts stale JSON from
old corrupted tool calls into the current context window. Once the shell eval
buffer picks up one garbled command, it cascades — every subsequent `terminal()`
call inherits the tainted buffer and replays the same garbage.

The ghosts are NOT emitted by the model — they're injected by the compaction
handler re-stitching old XML tool blocks. The parser then treats them as fresh
tool calls, which re-poisons the shell.

## Recovery

**There is no mid-session fix.** `/reset` does not clear the bash eval buffer.
The only recovery is:

1. Tell the user: "The shell is poisoned. Use `/new`."
2. Before exiting, write a recovery report:

```bash
write_file path="/home/john/.hermes/reports/session-YYYY-MM-DD-recovery.md"
```

Include:
- Every completed and pending task
- Exact commands the user needs to run
- Branch names, PR URLs, commit SHAs
- Any configuration changes made

3. The next session reads the recovery report and picks up where this one left off.

## Prevention

- When `terminal()` returns garbled output, do NOT retry the same command.
  The first garbled response is the canary. Retrying extends the poison.
- If three consecutive `terminal()` calls fail with unrelated-looking bash
  eval errors, declare the session terminally corrupted and write the recovery
  report immediately.
- Prefer `read_file`, `search_files`, and `patch` for filesystem operations
  — they bypass the shell entirely.
- For git operations, prefer `gh` CLI over raw `git` in terminal — `gh api`
  calls are less susceptible to buffer corruption.

## Example Recovery Report

```markdown
# Session Recovery — 2026-10-11

## Completed
- alpharunner worktree cleaned (sportscoach-current-voice-scope removed)
- iptvchannels fork deleted
- GitHub MCP configured (needs /reset)

## Remaining
- Music PR CI fix: branch fix/ci-skip-hermes-cli-tests ready, needs `gh pr create`
  against main (command below)

## Commands
gh pr create --repo sodium-elon/music-preferences \
  --base main --head fix/ci-skip-hermes-cli-tests \
  --title "fix: skip hermes_cli plugin tests in CI" \
  --body "..."
```