# Wake cue / chime dispatch — "no chime after gateway restart"

The wake ack you HEAR is a separate boundary from wake detection. Detection can
fire, record, and route correctly while the audible chime silently does nothing.
Diagnose the cue path on its own, not via STT.

## Symptom
- User: "wake word is broken, there used to be a chime."
- Logs show a clean wake chain: satellite detected -> bridge logged it -> gateway
  opened a wake turn -> recorded audio. Yet no chime plays.

## The dispatch chain (in the running gateway's pipeline.py)
    _play_wake_beep()            # called at lines ~732/742 on wake
      -> _play_wake_beep_blocking()
        -> play_text_alexa(cue_text or ".", target, notification_type="announce")
            builds {message,target,data:{type}} JSON
            POST {HASS_URL}/api/services/notify/alexa_media
            HEADER: Bearer {HASS_TOKEN}

Config-driven via env (all preserved across restart):
    HERMES_WAKE_CUE_OUTPUT=alexa
    HERMES_ALEXA_MEDIA_PLAYER=media_player.john_s_echo_5th_right
    HERMES_WAKE_BEEP_DURATION=0.60
    HERMES_WAKE_CUE_SETTLE_SECONDS=2.5
And config.yaml voice section has `beep_enabled: true`.

These ARE present after restart — so "chime gone" is almost never a missing
cue-config env var. It is a missing CREDENTIAL env var.

## Current diagnosis (check live code; historical cause may already be fixed)
In September 2026, missing HASS_TOKEN in the gateway process environment caused
silent cue failure. That was fixed: current `play_text_alexa` reads the shared
`~/.hermes/.env` via dotenv when process env lacks HASS_TOKEN. Do not diagnose
missing credentials from `/proc/<pid>/environ` alone anymore.

At the 2026-09-23 inspection, the installed code still sent `cue_text or "."`
as an Alexa `announce` to `media_player.john_s_echo_5th_right`; cue text was
empty; HA had `notify.alexa_media` registered, and the Echo was available,
unmuted, at volume 0.2. `_play_wake_beep_blocking` discards the boolean from
`play_text_alexa` and writes no cue outcome event, so a wake/record event proves
neither HA acceptance nor audibility. Inspect current failures before changing
code, and do not send an unsolicited speaker test; request explicit approval for
an audible probe. An HTTP 2xx itself is only dispatch evidence, not hearing.

## Read-only checks before an audible probe
1. Compare Tungsten detection, bridge receipt and gateway `wake`/`record` events
   in normalized timezone to establish whether cue path was reached.
2. Inspect current `pipeline.py` credential fallback and cue output/target/text
   in the running gateway environment; do not print tokens.
3. Check notify service registration and Echo state (mute/volume/availability).
4. Check gateway logs for `notify.alexa_media failed`; absence is inconclusive
   because accepted calls have no success event.
5. Only with speaker-test permission, probe an audible announcement; verify
   with John's physical report. Instrument accepted/rejected outcomes if needed
   before retesting, without treating accepted as audible.

## Debugging discipline (this is what the user needed most)
When the user says "you broke it" after you restart a gateway:
- Normalize timestamps across hosts/timezones FIRST (Tungsten is UTC+02,
  Palladium is UTC; the SAME event logs at 01:20:26 +02:00 and 23:20:26 UTC).
- Check whether the wake/satellite last DETECTED before or after your action.
- If detection predates your restart and is on a host you never touched, do NOT
  accuse your own restart — say what is broken with proof, not what you fear.
- Distinguish: wake fires/records (chain healthy) vs audio not transcribing
  (STT/capture) vs no audible chime (cue dispatch). Three DIFFERENT failures.