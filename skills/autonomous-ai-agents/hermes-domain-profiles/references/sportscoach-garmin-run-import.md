# SportsCoach Garmin Run Import Hardening

Use this as a concrete reference when a specialized Hermes profile must perform a domain workflow from Discord/Telegram/CLI, not just adopt a persona.

## Situation

John wanted the `sportscoach` profile, in character as Gunnery Sergeant Hartman, to treat requests like "add today's run" as an operational AlphaRunner/Garmin workflow:

1. Verify Garmin connectivity/session before assuming sync works.
2. Require the shoe before import unless John explicitly orders a no-shoe import.
3. Fetch/stage the run from Garmin MCP.
4. Sync deterministically into AlphaRunner.
5. Analyze the run before finalizing: HR drift/zones, cadence, stride length, lap pacing, shoe mileage/maintenance, and comparison to relevant prior runs.
6. Write the analysis into AlphaRunner structured notes and verify the database before claiming success.

## Profile hardening pattern

For this class of work, update all layers, not just one prompt:

- `SOUL.md`: durable mission/persona rules and hard workflow gates.
- `config.yaml` channel prompts: short trigger-specific reinforcement for gateway channels.
- `config.yaml` platform toolsets: ensure the messaging platform actually has `skills`, `terminal`, `file`, `code_execution`, and other tools needed for DB/MCP work. A persona with only the chat plugin enabled cannot do the mission.
- `config.yaml` `mcp_servers`: add the required domain MCP server when it must be available at startup.
- Profile-local skills: add/update class-level workflow skills under that profile when the process is domain-specific.

## Garmin MCP configuration shape

For the local Garmin MCP server used by AlphaRunner:

```yaml
mcp_servers:
  garmin_mcp:
    url: http://127.0.0.1:3030/mcp
    timeout: 180
    connect_timeout: 15
```

Verify with:

```bash
hermes --profile sportscoach mcp list
hermes --profile sportscoach mcp test garmin_mcp
```

A healthy test reports a connection and discovers Garmin tools such as `check-session`, `list-activities`, `get-activity`, `get-activity-details`, `get-activity-splits`, and `get-activity-hr-zones`.

## AlphaRunner run-import expectations

The profile-local skill should encode these gates:

- Missing shoe blocks import; ask John for the shoe before proceeding.
- Use Garmin MCP/session checks before sync.
- Do not fabricate activity data if Garmin auth/connectivity fails.
- Use the project’s deterministic sync command rather than hand-inserting fantasy rows.
- Analyze before final notes.
- Store structured analysis in AlphaRunner `coaching_notes`; shoe-specific notes go in `shoe_observations` when available.
- Verify by querying back run + shoe + coaching note before reporting success.

## Restart pitfall

After profile config changes, restart the profile gateway so live Discord/Telegram picks up toolset/MCP/prompt changes. If an approval guard blocks the restart, do not retry around it; tell John the exact restart command to run.

Example:

```bash
systemctl --user restart hermes-gateway-sportscoach.service
```
