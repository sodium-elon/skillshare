# Profile-scoped persistent approvals

Use this when a domain profile repeatedly asks for approval for the same narrow, intentional maintenance command across sessions.

## Distinguish the approval source first

Hermes can prompt from two different layers:

1. **Dangerous-command patterns** such as recursive deletion. These have stable pattern keys and support permanent approval.
2. **Tirith content findings** such as `mass_file_deletion`. Tirith approvals are intentionally session-scoped; an `always` response is reduced to session approval because a broad content-level exemption would suppress unrelated future findings.

Inspect the approval description, `pattern_key`, and `allow_permanent` payload or the blocked tool result. Do not assume every deletion prompt is the ordinary `rm` detector.

## Narrow persistent solution

For a repetitive, verified-safe cleanup:

1. Canonicalize the workflow to one or two standalone commands with absolute paths.
2. Put only those command shapes in the target profile's top-level `command_allowlist`.
3. Use exact strings where practical; otherwise use a narrow shell-style glob anchored to the project and scratch directory.
4. Update the profile-local workflow skill so future sessions generate the allowlisted command shape consistently.
5. Keep each cleanup command standalone. The command shortcut deliberately refuses commands containing shell operators such as `&&`, `;`, pipes, redirections, backticks, or command substitutions.
6. Restart only the affected profile gateway so its in-memory permanent approval set reloads.
7. Verify both sides: representative intended commands match the allowlist, while canonical inputs, arbitrary home files, and unrelated deletion commands do not.

Example shape:

```yaml
command_allowlist:
  - rm -f /absolute/workspace/staged-transport.json
  - rm -f /absolute/workspace/repo/tmp/*
```

The workflow skill should still require listing exact artifacts created by the current run. The allowlist glob controls approval, not which files the agent ought to choose.

## Safety boundaries

- Do not set `approvals.mode: off` merely to silence one recurring cleanup.
- Do not persist a generic `rm -f *`, recursive-delete category, home-directory wildcard, or Tirith rule exemption.
- Hardline blocks and user-defined deny rules continue to outrank the allowlist.
- Persistent approval is profile-local. Editing the default profile does not fix a specialist profile, and vice versa.
- A successful systemd restart is not enough: confirm a new PID, active state, and fresh adapter startup logs.
