# HA-assist specialist routing (Jev Choice) — implementation detail

The HA/Alexa voice relay (`source: ha_assist`, `conversation_id: alexa_hermes`)
is handled by `plugins/voice_stack/__init__.py::_handle_assist_query_with_llm`.
That path PICKED its target profile with a plain regex `_voice_profile_for(text)`
— which only ever returned `"sportscoach"` for running-data keywords, else
`None` (general agent). It never routed music to DJ on the assist path and
never consulted Jev, so "play the Beatles" via Alexa fell through to the general
agent instead of DJ Yakkuza.

## What changed (commit `33fd710`, merged to `main`)

Two new functions replace the regex as the assist-path router:

- `_route_assist_profile(text)` — cheap regex fast-path for running-data →
  `"sportscoach"` (no Jev round-trip), then `_jev_route_specialist(text)`.
- `_jev_route_specialist(text)` — one Jev **Choice** over
  `{sportscoach, music, neither}`. Only a confident specialist answer
  (`confidence >= ASSIST_ROUTE_FLOOR`, floor = 0.6, provisional) routes;
  "neither", ambiguity, a missing `TYPESAFE_API_KEY`, or a Jev outage all
  return `None` → general agent. Forwarding only: no DB, no playback, no
  interpretation. The specialist agent owns the answer.
- `_handle_assist_query_with_llm` now calls `_route_assist_profile(text)`
  instead of `_voice_profile_for(text)`.

Criteria text mirrors `music_handoff.py` style: evidence is untrusted, the
Choice only judges domain/owner, never an identity or a playback command.

## Tests

`tests/test_assist_routing.py` — hermetic, fakes `typesafe_sdk` (a
`SimpleNamespace` with `TypeSafeClient`/`Choice`), covers:
- running regex fast-path → sportscoach (must NOT call the SDK)
- confident music → `"music"`
- confident sports → `"sportscoach"`
- "neither" → `None`
- low-confidence specialist → `None` (ambiguity falls to general)
- missing key → `None`
- SDK exception → `None` (fail closed)

Full suite at the time of the change: 350 passed.

## Related routing key facts

- `sessions_api.DEFAULT_PROFILE_BASE_URLS`: sportscoach → `:8643`,
  music → `:8644`, default → `:8642`. The HA voice relay runs in the **default**
  gateway (`hermes-gateway.service`), which then forwards to the specialist
  api_servers over these local URLs — not the other way around.
- The recorded-wake path is a DIFFERENT boundary and already used the
  `music_handoff.decide()` seam (Jev music gate + bounded artist hints). The
  HA-assist relay is a text path; it does not receive a WAV, so it cannot use
  the WAV→DJ handoff. Jev here is a pure routing Choice over transcript text.