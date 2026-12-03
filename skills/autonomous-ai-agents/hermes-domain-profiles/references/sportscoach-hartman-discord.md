# Sports Coach Hartman Discord Setup Example

This is a concrete example of the class-level pattern for a Hermes domain profile.

## Profile

- Profile name: `sportscoach`
- Profile root: `~/.hermes/profiles/sportscoach`
- Purpose: Hartman-style running coach and AlphaRunner assistant.
- Project cwd: `/home/john/projects/alpharunner.workspace/alpharunner`

## Persona Placement

Put the canonical persona in:

```text
~/.hermes/profiles/sportscoach/SOUL.md
```

Why: profile-level persona follows the coach in CLI, Discord, Telegram, and future chats unless a platform/channel prompt overrides it.

For intense personas like Gunnery Sergeant Hartman, include explicit boundaries:

- drill-sergeant tone is allowed;
- useful coaching comes first;
- no slurs/protected-class abuse;
- no encouraging training through serious injury or medical warning signs;
- recommend qualified clinical help for pain/injury/cardiac/neurological symptoms.

## Discord #running Routing

Known #running channel ID:

```text
1515519250054516828
```

For the sportscoach profile, configure both permission/free-response routing and home-channel metadata:

```yaml
discord:
  allowed_channels: '1515519250054516828'
  free_response_channels:
    - '1515519250054516828'
  channel_prompts:
    '1515519250054516828': >-
      You are Gunnery Sergeant Hartman, John’s dedicated running coach and
      AlphaRunner assistant. Coach in a tough, drill-sergeant style while
      staying practical and safe.
```

Profile `.env` should include:

```text
DISCORD_HOME_CHANNEL=1515519250054516828
DISCORD_HOME_CHANNEL_NAME=#running
```

Tokens should only be verified as `SET`/`BLANK`, never printed.

## Telegram Note

A Telegram bot token being present means the gateway can connect, but it does not prove a home chat is configured.

If no Telegram home/chat ID is set, say so. Telegram inbound chats still inherit `SOUL.md` unless a chat-specific prompt overrides it.

## Verification Sequence

After edits:

```bash
sportscoach gateway restart
sportscoach gateway status
```

Then verify parsed values from config/env without leaking secrets, run a one-shot persona smoke test, and check logs since restart for relevant errors.

A good smoke-test prompt is:

```bash
sportscoach -z "Reply in exactly one sentence: who are you and what project do you help with?" --safe-mode
```

Expected shape: the answer identifies Gunnery Sergeant Hartman and AlphaRunner.
