# Voice Queries Against Home Assistant Data and Assist Entity Resolution

Use this reference when a wake-word request can be answered from Home Assistant data, or when one exposed HA entity resolves by voice while another apparently identical entity returns `no_valid_targets`.

## Source selection for weather questions

Home Assistant's `weather.get_forecasts` action is entity-bound. Inspect the live service schema before assuming it accepts a city. In current HA versions its useful inputs are:

- `entity_id`
- `type` (`daily`, `hourly`, or `twice_daily`, depending on the integration)

It does **not** dynamically retarget an entity with `city`, `latitude`, or `longitude`. Unknown location fields can produce HTTP 400. A weather entity such as `weather.forecast_home` remains tied to the coordinates configured for that integration instance.

Routing policy:

1. Inspect available `weather.*` entities and their friendly names.
2. Read HA's configured `location_name`, timezone, and country before equating `forecast_home` with a named city.
3. Route “weather at home/here” to the home weather entity.
4. Route a named place to HA only when a matching location-specific weather entity exists.
5. For arbitrary unconfigured cities, use a current external weather source rather than returning the home forecast.
6. For recurring locations, add the weather integration again with fixed coordinates (Met.no), or create a zone and a location-bound integration instance (for example Open-Meteo). Do not create one entity per one-off city query.
7. Verify with a normal `weather.get_forecasts` call and compare the returned forecast location/context; never infer location from the generic entity ID alone.

## Differential debugging for Assist target resolution

When CNN works but another channel script does not, compare every layer before renaming or duplicating scripts:

1. Confirm both entities exist and are available in `/api/states`.
2. Compare `friendly_name`, `last_triggered`, and domain.
3. Query `homeassistant/expose_entity/list` over the authenticated HA WebSocket API and confirm both are exposed to `conversation`.
4. Query `config/entity_registry/list`; compare `name`, `original_name`, `aliases`, `disabled_by`, `hidden_by`, and platform.
5. Replay the exact transcript through authenticated `POST /api/conversation/process` with `agent_id: conversation.home_assistant`.
6. Record raw `response_type`, speech, `data.code`, and successful/failed targets.
7. Only when the exact command fails, try the script-native grammar (`run <name>` or `activate <name>`). Stop at the first accepted form because these probes can execute the script.
8. Verify execution using both the script's new `last_triggered` value and the downstream media player's `media_title` or state.

If two scripts are equally present and exposed but one repeatedly returns `no_valid_targets`, the failure is in HA Assist's target-name resolution—not the wake word, STT, script service, or Hermes tool availability. Numeric names are a useful hypothesis, not proof; test variants rather than declaring the cause from appearance.

## Repair order for a name-resolution failure

1. Inspect the source script definitions before editing registry metadata. Compare the working and failing YAML/config entries, including aliases and display names.
2. Preserve the entity ID so automations and dashboards do not break.
3. Prefer an HA-native registry name or alias repair. Read it back because some entity platforms ignore aliases.
4. If aliases remain null or are not indexed by Assist, try a stable nonnumeric registry name and test the actual STT transcript against it.
5. Add a deterministic voice-adapter mapping only when HA-native resolution cannot represent the spoken form reliably.
6. Never report success from a service call alone; verify script and media-player state.

## Operational cautions

- Treat an exact replay as potentially state-changing. Use read-only registry/exposure inspection first.
- A user asking why a failed channel command did not work does not automatically authorize arbitrary channel switching. Limit execution probes to the originally requested target and explain the side effect.
- Do not evade an approval denial when retrieving HA configuration. Stop at that boundary and request authorization for the read-only copy or inspection.
