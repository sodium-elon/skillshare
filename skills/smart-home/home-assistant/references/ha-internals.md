# HA Integration Internals — Code Walk

How the Home Assistant integration is wired into Hermes internally.
Use this map when debugging, extending, or answering "where does X live?"

## Dual Activation from a Single Token

Both the toolset and the gateway platform activate from `HASS_TOKEN` alone.
There is no separate "enable platform" config needed beyond the token.

### Env → Platform Auto-Wiring

`gateway/config.py` lines ~1783-1792:

```python
# Home Assistant
hass_token = getenv("HASS_TOKEN")
if hass_token:
    if Platform.HOMEASSISTANT not in config.platforms:
        config.platforms[Platform.HOMEASSISTANT] = PlatformConfig()
    config.platforms[Platform.HOMEASSISTANT].enabled = True
    config.platforms[Platform.HOMEASSISTANT].token = hass_token
    hass_url = getenv("HASS_URL")
    if hass_url:
        config.platforms[Platform.HOMEASSISTANT].extra["url"] = hass_url
```

Key insight: `HASS_TOKEN` presence alone flips `enabled = True` on the
`Platform.HOMEASSISTANT` config entry AND copies the token into `PlatformConfig.token`.
The URL comes from `HASS_URL` (default `http://homeassistant.local:8123`).

### Toolset Activation

`tools/homeassistant_tool.py`:

```python
def check_requirements() -> bool:
    return bool(os.getenv("HASS_TOKEN"))
```

All four tools (`ha_list_entities`, `ha_get_state`, `ha_list_services`,
`ha_call_service`) share this check — they only register when `HASS_TOKEN`
is set.

## Platform Adapter — Webhook Type

The HA platform adapter is NOT a standalone file under
`gateway/platforms/homeassistant.py`. Instead, it's registered as a
**webhook-type platform** and handled by `gateway/platforms/webhook.py`.

In `webhook.py` line ~76, HA appears in a set of platform names that
use the webhook adapter infrastructure:

```python
{"matrix", "mattermost", "homeassistant", "email", "dingtalk", ...}
```

This means the HA gateway adapter uses the same aiohttp webhook server
infrastructure (default port 8644) as other webhook-based platforms.

## Platform Enum

`gateway/config.py` line ~229:

```python
HOMEASSISTANT = "homeassistant"
```

Part of the `Platform` enum, alongside TELEGRAM, DISCORD, etc.

## Gateway Startup

`gateway/run.py` → `_create_adapter()` method (~line 9030) creates adapters
for each configured platform. The HA platform flows through the standard
adapter creation path, using the webhook platform infrastructure.

## Security — Blocked Domains

`tools/homeassistant_tool.py` blocks these service domains to prevent
arbitrary code execution on the HA host:

```python
_BLOCKED_DOMAINS = {
    "shell_command",      # arbitrary shell commands
    "command_line",       # sensors/switches that execute commands
    "python_script",      # scripted Python execution
    "pyscript",           # broader scripting integration
    "hassio",             # addon control, host shutdown/reboot
    "rest_command",       # HTTP requests from HA server (SSRF vector)
}
```

Entity ID validation: `^[a-z_][a-z0-9_]*\.[a-z0-9_]+$`

## Event Flow (Gateway Platform)

1. HA WebSocket subscribes to `state_changed` events
2. Events are filtered by `watch_domains` / `watch_entities` / `ignore_entities`
   (from `config.yaml` → `platforms.homeassistant.extra`)
3. Cooldown: `cooldown_seconds` (default 30) prevents event spam per entity
4. Filtered events formatted as human-readable messages (domain-specific format)
5. Delivered to the agent as inbound messages
6. Agent responses sent back as HA persistent notifications via
   `persistent_notification.create`

## Official Docs

- HA messaging setup: `website/docs/user-guide/messaging/homeassistant.md`
- HA tools reference: `website/docs/user-guide/features/tools.md`
- Environment variables: `website/docs/reference/environment-variables.md`
