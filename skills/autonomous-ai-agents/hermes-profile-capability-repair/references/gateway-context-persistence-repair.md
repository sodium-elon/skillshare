# Gateway Context Persistence Repair

Use this reference when a profile remembers nothing between messaging-platform replies, repeatedly asks for project/task context it just had, or appears to work successfully but loses the transcript on the next turn.

## Failure classes to separate

1. **Routing failure** — `sessions/sessions.json` points the chat key at the wrong or stale session.
2. **Compression persistence failure** — compression rotates to child sessions that contain no summary/messages, so the next turn loads an empty continuation.
3. **Summary-provider failure** — the auxiliary compression model is sent through an incompatible provider and summaries fail.
4. **Database persistence failure** — SQLite/FTS corruption makes `append_message` fail even when routing and model context are correct.
5. **Model behavior** — consider this only after proving routing, compression, and persistence are healthy.

Do not blame the model first. The model cannot remember context the gateway failed to persist.

## Read-only diagnosis

### 1. Correlate the user-visible failure with gateway logs

Look for the exact inbound message and nearby events:

- `Session split detected: <parent> → <child> (compression)`
- `Session DB append_message failed`
- `Failed to generate context summary`
- stale session pruning or cache invalidation

A contextless reply immediately followed by a compression split is strong evidence of a persistence failure.

### 2. Inspect the routing index and canonical database separately

`sessions/sessions.json` is only the gateway routing index. `state.db` is canonical.

For recent platform sessions, inspect:

- `sessions.id`, `parent_session_id`, `end_reason`, token counters
- actual `messages` row counts per session (do not trust only `sessions.message_count`)
- whether compression children contain a compaction summary and latest user turn

A chain of `end_reason='compression'` parents followed by zero-message children is a smoking gun.

### 3. Check version skew before inventing a local patch

Compare the installed checkout with `origin/main` and search upstream history for gateway/compression/session fixes. Context persistence has several coupled layers; a current upstream repair is safer than cherry-picking one symptom fix without its prerequisites.

Important coupling: do **not** enable in-place compression on old code unless the guard and `session_db` persistence fixes are present. Older combinations can falsely report successful compaction or overwrite history.

### 4. Check SQLite and both FTS indexes

Run `PRAGMA quick_check` and `PRAGMA integrity_check`. Errors such as `fts5: corruption ... messages_fts` explain missing persisted turns even when the core tables remain readable.

Before repair, make a consistent SQLite online backup with `sqlite3.Connection.backup()`; copying only the main DB file can miss WAL state.

Repair external-content indexes from the canonical `messages` table:

```sql
INSERT INTO messages_fts(messages_fts) VALUES('rebuild');
INSERT INTO messages_fts_trigram(messages_fts_trigram) VALUES('rebuild');
```

Then verify:

```sql
PRAGMA quick_check;
PRAGMA integrity_check;
INSERT INTO messages_fts(messages_fts, rank) VALUES('integrity-check', 1);
INSERT INTO messages_fts_trigram(messages_fts_trigram, rank) VALUES('integrity-check', 1);
```

Also transactionally insert and roll back a probe message to prove the message-table triggers populate FTS.

## Controlled repair

1. Preserve dirty source changes as both a patch and a named Git stash.
2. Inspect the diff before restoring it. Do not reapply generated lockfile churn or accidental redactor substitutions over clean upstream code.
3. Fast-forward the shared Hermes checkout.
4. Refresh the editable venv dependencies with the project’s configured installer.
5. Run config migration for the target profile.
6. Set `compression.in_place: true` only on fixed code.
7. Run focused compression/gateway regression tests.
8. Restart only the authorized profile service when the user requested selective impact.

### Selective restart warning

`hermes update` may auto-restart **all** running gateways because code is shared. When only one profile may be interrupted, perform the source/dependency update manually and restart that profile’s systemd service explicitly.

The terminal safety guard can false-positive on any command containing `gateway` plus `restart`, even when targeting another profile. With explicit user authorization, use the documented temporary-script workaround from the main Hermes skill. Never use it without authorization.

A systemd restart may spend the full configured drain timeout waiting for active work. After a command timeout, inspect service state and PID before retrying; the restart may have completed successfully moments later.

## Auxiliary routing verification

Do not infer success from configuration alone. Resolve the live auxiliary client for `compression` using the target profile’s `HERMES_HOME`, then make a tiny exact-response call. Verify the resolved client type, provider/model pair, and response. Repeat for title generation when logs showed the same provider mismatch.

This catches the failure mode where an auxiliary model slug from one provider is accidentally sent through the primary provider’s transport.

## Final verification checklist

- Target gateway has a new PID and is `active/running`.
- Other profile gateway PIDs are unchanged when selective restart was required.
- Telegram/other target platform has an established connection or successful adapter startup.
- Stale poisoned routing entry was pruned or intentionally reset.
- SQLite quick/integrity checks return `ok`.
- Canonical message count equals both FTS index counts.
- Transactional FTS trigger probe succeeds.
- Live compression auxiliary probe succeeds.
- Focused regression tests pass.
- Report any active work interrupted by the authorized restart; repository writes may remain on disk even if the agent turn was terminated.
