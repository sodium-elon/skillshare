# Profile gateway env isolation + TypeSafe secret resolution

Two independent credential bugs, seen live in the same session, that both made the
music pipeline fail AFTER catalog lookup succeeded. Learn the two-signal split below
— it explains most "she found the song but nothing played" reports.

## The two research paths (why "found it" ≠ "played it")

DJ resolves a request through TWO independent paths with DIFFERENT dependencies:

1. **Apple iTunes Search API** (`music._catalog()` → `https://itunes.apple.com/search`,
   plain `urllib` HTTP, read-only). Needs NO api key. This is what finds/verifies that
   a real song exists ("Beau Dommage / Harmonium", "Jolene by Dolly Parton").
2. **`web_search`** (brave-free backend). Needs `BRAVE_SEARCH_API_KEY`. Used for
   *judgment/ranking*: "which is the **top** song", recommendation research, or a
   subjective-verification step before dispatch.

A request like "play a **top** French-Canadian song" is classified by Jev as the
`BOTH`/research route → it MUST do research + judgment before dispatch. The visible
"I found X — want me to play it?" text came from path 1 (works without BRAVE). When
John says "yes", DJ enters the path-2 research/verify step — and THAT is where a
missing `BRAVE_SEARCH_API_KEY` silently kills the turn (145 identical failing
`web_search` calls → 150-iteration budget exhausted → `play_alexa_media` never called).

So the symptom "it found a song but nothing was dispatched" does NOT mean the catalog
failed. It means path 2 (web research) is down. Inspect the turn's tool calls for the
`web_search ... BRAVE_SEARCH_API_KEY is not set` signature before touching playback.

## Profile gateways do NOT inherit the root .env

Each Hermes profile gateway runs with `HERMES_HOME=/home/john/.hermes/profiles/<name>`
(set in its systemd unit; `systemctl --user cat hermes-gateway-<name>` confirms it).
`~/.hermes/.env` is the DEFAULT profile's env only — coder/music/sportscoach gateways
do NOT read it. A key present in the root `.env` but absent from a profile's own
`.env` will be `<KEY> is not set` inside that profile, even though it looks "configured".

Shared FUNCTIONAL keys that must be reconciled per profile (copy from root `.env`):

    BRAVE_SEARCH_API_KEY
    HASS_TOKEN
    HASS_URL
    HERMES_HA_WS_TOKEN
    OPENROUTER_API_KEY
    GLM_API_KEY
    KIMI_API_KEY
    HERMES_SPOTIFY_CLIENT_ID
    TYPESAFE_API_KEY        (see TypeSafe section)

Do NOT reconcile platform BOT tokens — `DISCORD_*` and `TELEGRAM_*` are per-bot
identity (DJ, Ria, Coach are different Discord bots). Copying them swaps one bot for
another.

Diagnostic pattern: when any profile tool fails with `'<KEY>' is not set`, check the
PROFILE's `.env` against the root `.env` — do not assume the root key is visible.
Reconcile the exact key into the profile `.env`, then `systemctl --user restart` that
profile's gateway. Verify with `cat /proc/<MainPID>/environ | tr '\0' '\n' | grep KEY`.

## TypeSafe (Jev) secret resolution — a latent, profile-wide outage

`music._load_api_key()` resolves the Jev key as:

    key = os.getenv("TYPESAFE_API_KEY", "")
    if not key:
        candidate = f"{HERMES_HOME}/secrets/typesafe.env"

The canonical secret lives at `~/.hermes/secrets/typesafe.env`. The DEFAULT gateway
has `HERMES_HOME=/home/john/.hermes` so it finds it. But **coder/music/sportscoach
gateways run with `HERMES_HOME=/home/john/.hermes/profiles/<name>`**, so `_load_api_key()`
looks at `/home/john/.hermes/profiles/<name>/secrets/typesafe.env` — which does not
exist. The net effect is Jev is silently DEAD for all three profile agents: every
`music.resolve()` / music_handoff / `_jev_route_specialist` running INSIDE a profile
gateway raises `TypeSafeUnavailable` and falls to the "TypeSafe API (Jev) is
unavailable" string. (A router running in the DEFAULT gateway is unaffected.)

This is NOT caught by unit tests — tests stub `_load_api_key`/the SDK. Detect it live:

    HERMES_HOME=/home/john/.hermes/profiles/music \
      /home/john/.hermes/hermes-agent/venv/bin/python -c \
      "from dotenv import load_dotenv; load_dotenv('/home/john/.hermes/profiles/music/.env'); import sys; sys.path.insert(0,'/home/john/.hermes/plugins'); from voice_stack import music; print(len(music._load_api_key()))"

prints `0`/`EMPTY` when broken.

RESOLVED (chosen over the `.env` copy): make `_load_api_key()` single-source again by
falling back to the ROOT secret. Final implementation resolves in precedence order:

    1. TYPESAFE_API_KEY env var (explicit override)
    2. $HERMES_HOME/secrets/typesafe.env   (profile-local override, if ever used)
    3. ~/.hermes/secrets/typesafe.env      (the single shared source — this wins for
       all profile gateways, whose HERMES_HOME points at .../profiles/<name>)

The per-profile `TYPESAFE_API_KEY` entries added as a stop-gap were then REMOVED
(all three profiles back to 0 entries) — the key lives in exactly one file again,
in `~/.hermes/secrets/typesafe.env`. Live proof: `HERMES_HOME=<profile-dir>` with no
key in that profile's `.env` still resolves (len 108) and a real Jev call returns `0.99`.

### Testing `_load_api_key` precedence (conftest stubs it)

`tests/conftest.py` autouse fixture replaces `music._load_api_key` with `lambda: ""`
for hermeticity, so a test that calls the module attribute gets the stub. Capture the
REAL function reference at IMPORT TIME (module-level, before fixtures run):

    from plugins.voice_stack import music
    _REAL_LOAD_API_KEY = music._load_api_key   # bound before conftest patches it

then call `_REAL_LOAD_API_KEY()` in the tests. For the root path, monkeypatch HOME to
a temp dir and `_write` a fixture `secrets/typesafe.env`; for the empty case, point
HOME at an empty dir so the test can't leak to the real `~/.hermes/secrets/typesafe.env`
(the failure mode that showed up as `assert '' == 'apikey_...'`).

## Failing tool loops burn the whole turn

When a tool dependency is dead (e.g. missing BRAVE key), the model can re-issue the
identical failing call dozens of times and exhaust `agent.max_turns` (150) before it
ever reaches the real side-effect (playback dispatch). The loop guardrail warns
(`repeated_exact_failure_warning`) but with `tool_loop_guardrails.hard_stop_enabled:
false` it only warns — the loop runs to completion and the turn dies silently.

For a profile that legitimately can fail on external research (music/coding), prefer
`tool_loop_guardrails.hard_stop_enabled: true` so a dead dependency fails fast
(after `hard_stop_after.exact_failure`, default 5) instead of spinning to
`max_iterations_reached`.

## Repair-and-verify order that actually worked

1. Find the failure signature in the gateway's `logs/agent.log` (the repeating tool
   error), not in the voice-events file.
2. Reconcile the missing key into the profile `.env` (root copy), or fix the code
   path that resolves the wrong `HERMES_HOME`.
3. Restart ONLY the affected profile gateway; poll `SubState` through the
   restart-drain window (see SKILL.md deployment section — `stop-sigterm` self-clears).
4. Verify two levels: (a) key resolves in that profile's `HERMES_HOME`, (b) a REAL
   (unmocked) Jev/catalog call returns a sensible answer.
5. Do NOT issue the actual `play_alexa_media` dispatch yourself — physical playback is
   John's to confirm. Prove read-only resolve works and hand him the one-line voice
   test ("play Jolene by Dolly Parton").