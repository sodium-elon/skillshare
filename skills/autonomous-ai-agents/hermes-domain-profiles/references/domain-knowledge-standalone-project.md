# Domain knowledge as a standalone project (verified case: DJ Yakkuza music-preferences, 2026-09-27)

Concrete instance of the "Domain-owned knowledge across channels" section:
John's music taste store for the `music` profile (DJ Yakkuza), reached via
Discord, Telegram, Hey Jarvis voice, and Alexa/Home Assistant.

## What happened, in order

1. First implementation landed inside `hermes-voice-ha-integration` (a routing
   plugin repo) as a voice-stack feature. John rejected the boundary: the
   preference store is "an entire project on itself" — voice is just one ingress.
   The PR was closed as superseded; tested source was preserved and moved.
2. Standalone project: `/home/john/projects/music-preferences.workspace/music-preferences`
   (private GitHub remote), owning Postgres `music` schema extensions, the
   `hermes-music-memory` CLI, Jev classification, migrations, tests, CI, and the
   canonical `skills/music-domain/SKILL.md`.
3. Credential wiring initially was README-only in `env-profiles/` — John refused
   to approve until the app actually read credentials from the wrapper
   env-profiles, iptvchannels-style. Fixed with a versioned systemd drop-in
   (`deploy/hermes-gateway-music.conf`) carrying
   `EnvironmentFile=<wrapper>/env-profiles/prod.env` (0600, `KEY=value` syntax),
   plus explicit `local.env` sourcing for CLI/test use.
4. Trial before approval: John authorized installing the unmerged feature
   branch, wiring env, applying additive schema + restricted LOGIN
   (`music_memory_runtime`, no admin `SET ROLE` path), restarting only the
   music gateway (twice), and verifying durable recall. Only the GitHub merge
   stayed gated; he then merged and the main branch was re-checked out,
   rebuilt, and installed artifacts byte-compared against merged main.

## Architecture decisions that generalized

- One domain profile = one agent across all channels. Transports are
  provenance (`source_platform`, session/message IDs on evidence rows), never
  separate taste state. No preference logic in the voice plugin, channel
  prompts, or adapters.
- Existing shared infra reused: Postgres `palladium` DB + `music.artist_names`
  (canonical artists, MusicBrainz `mbid`) instead of a new database. DuckDB
  rejected: concurrent multi-writer OLTP, not analytics.
- Preference evidence vs. knowledge vs. lifecycle kept in separate tables;
  explicit durable likes/dislikes outrank request-frequency inference;
  playback failure is never a dislike; "not tonight" is a scoped, expiring
  temporary exclusion.
- Idempotent ingestion keys (`platform:chat:message:kind`) make cross-channel
  retries safe; semantic collisions are rejected, not silently absorbed.
- A per-turn CLI/library needs no new daemon or port: the existing profile
  gateway + Postgres provide persistence and reboot survival (enabled units +
  linger). Claims of reboot survival must be distinguished from a tested
  reboot.
- Profile memory (USER.md) can become a competing fake source of truth for
  domain facts; when a durable store becomes authoritative, replace those
  entries with a pointer or remove them, preserving evidence backups.
- A placeholder value in env-profiles (3-char stub where a real API key
  belonged) fails silently; verify credential *values* end-to-end, not just
  key presence.

## Verification ladder actually used

1. Isolated DB integration tests (temp database, never production person key).
2. Red/green privilege tests under the restricted LOGIN (denied: other schemas,
   CREATE TABLE, protected columns).
3. Idempotent migration + reconciliation dry-run before apply, with backups.
4. Live Jev probe with measured latency; fail-closed on low confidence.
5. Restart the target profile gateway (authorized), verify every adapter
   reconnects, credentials present in the new PID's environment.
6. Fresh agent conversation must answer from the durable store (tool chain
   visible: skill → CLI → DB), not from memory/session search.
7. Second restart, re-read the row, re-ask. Then post-merge: checkout main,
   rebuild, `cmp` installed wheel/skill/drop-in against repo HEAD.

## Failure modes observed (all fixed in-flight)

- Engineering card closed "done" with work left only in its ephemeral scratch
  worktree → fixes missing from the remote branch until a follow-up re-pushed.
- Worker on quota-exhausted primary exited rc=0 without a terminal kanban
  call → counted as protocol violation, card auto-blocked; fixed by wiring an
  OpenRouter fallback on the profile, then unblock + dispatch.
- `respawn_guarded: active_pr` every dispatch tick while a PR gate was open —
  verification had to run as a separate card on another profile.
- EnvironmentFile cannot parse `export KEY=...` shell syntax; wrapper env files
  must be `KEY=value` only.
