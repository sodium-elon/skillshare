# Playback-guard over-reach, voice-clarify limits, and lookup unblocking (2026-10)

Three failures that all surface as "the agent said/asked something but nothing
happened." Each is a durable fix, not an environment quirk.

## 1. Playback substring guard blocked the DJ from self-improving

The music-profile `music_playback` plugin's `pre_tool_call` hook scanned the FULL
args JSON of **every** tool for playback substrings (`music_playback_dispatch`,
`play_media`, `play_alexa_media`, `ha_conversation.py`). A `skill_manage`/`patch`
writing the `music-domain` skill — whose body legitimately documents those exact
strings — matched the regex and was blocked with the playback GUIDANCE. Symptom:
the DJ repeatedly hit *"Playback must use music_playback_dispatch; first load
skill_view(name='music-domain') this turn"* on `skill_manage`/`patch`, so it could
not edit its own skill (self-improvement). Timing ("load skill and edit in the same
turn") does NOT help — the block is content-based, not turn-based.

Fix: short-circuit content-editing tools (`skill_manage`, `write_file`, `patch`,
`memory`, `todo`) BEFORE the playback scan; only scan playback-capable tools
(`terminal`, `execute_code`, `ha_call_service`, and playback-named tools).

## 2. Voice confirmations are yes/no only

`voice_stack/alexa_confirmation.py` arms a follow-up listen ONLY for a binary
question (`eligible_confirmation`: "did/do you mean X?", "should I/shall I ...?",
or coach's terminal "confirm X is Y."). A multi-choice or open question ("which of
these two shoes?") is spoken one-way and does **not** arm a listen — the answer is
lost. Separately, the interactive `clarify` tool returns *"Clarify tool is not
available in this execution context"* on the api_server/voice path.

Therefore over voice: phrase any genuine clarification as ONE yes/no question
naming the top candidate ("Did you mean X — yes or no?"), never call the `clarify`
tool, and if a resolver has a safe default, do not ask at all (no routine
reconfirmation). This applies to Sportscoach shoe picks as much as DJ music.

## 3. Unblocking read-only catalog/DB/Brave lookups in a profile

The profile's read-only lookups (iTunes `itunes.apple.com/search`, Brave search,
`hermes-music-memory` DB) were approval-gated because `approvals.mode: manual` plus
a `command_allowlist` that lacked them — every terminal call timed out awaiting
approval. `command_allowlist` entries are command text / fnmatch globs and must NOT
contain shell operators. Add entries such as:

```yaml
command_allowlist:
  - curl *itunes.apple.com*
  - curl *api.search.brave.com*
  - hermes-music-memory *
  - python *resolve_music.py*
```

Only firecrawl/tavily/exa/parallel support `web_extract` (each needs its own key);
`brave-free` is search-only. The DJ's catalog verification is the iTunes JSON API,
not page-extract — so `web_extract` is usually unnecessary once the catalog lookup
is allowlisted.