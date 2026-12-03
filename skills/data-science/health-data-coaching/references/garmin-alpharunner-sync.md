# Garmin → AlphaRunner Run Sync

The live workflow for importing John's Garmin runs into the AlphaRunner Postgres database. This is the real production system; the generic SQLite shape in SKILL.md is a pattern for new projects only.

## Locations

- Workspace root: `/home/john/projects/alpharunner.workspace/`
- App + scripts: `alpharunner/` (sync: `scripts/garmin/sync.ts`, docs: `scripts/garmin/README.md`)
- Env: `env-profiles/local.env` (dev) / `env-profiles/prod.env` (prod), provides `DATABASE_URL`
- Staged file: `garmin-staged.json` at the workspace root (next to `import-seed.json`)
- Garmin MCP server: `http://127.0.0.1:3030/mcp` (streamable HTTP, loopback-only; the sportscoach profile exposes it natively as `garmin_mcp` tools — other profiles use curl)

## Step 0 — Dedup check first

Query the DB for already-imported Garmin IDs before fetching anything:

```bash
set -a; . /home/john/projects/alpharunner.workspace/env-profiles/local.env; set +a
psql "$DATABASE_URL" -P pager=off -c \
  "SELECT garmin_activity_id, date, distance_km, workout_intent FROM alpharunner.runs ORDER BY date DESC LIMIT 10;"
```

Only stage activities whose IDs are absent. John's "sync my runs" may include a run newer than anything in the DB — check Garmin's list first, not just the DB.

## Step 1 — Stage from the Garmin MCP server

Plain curl JSON-RPC works; a `mcp-session-id` header was not required in practice. Responses are SSE — parse lines starting with `data: `.

Per activity, call four tools and assemble the results:

| Field | MCP tool | Args |
|---|---|---|
| `listItem` | `list-activities` | `{"limit": 10, "start": 0}` |
| `detail` | `get-activity` | `{"activityId": "24012142764"}` |
| `splits` | `get-activity-splits` | `{"activityId": "..."}` |
| `hrZones` | `get-activity-hr-zones` | `{"activityId": "..."}` |

Minimal sequence (repeat `tools/call` per tool, incrementing `id`):

```bash
curl -s -X POST http://127.0.0.1:3030/mcp \
  -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"hermes","version":"1.0"}}}'
curl -s -X POST http://127.0.0.1:3030/mcp \
  -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","method":"notifications/initialized"}'
curl -s -X POST http://127.0.0.1:3030/mcp \
  -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"list-activities","arguments":{"limit":10,"start":0}}}'
```

Assemble with Python: strip `data: `, `json.loads`, extract `result.content[0].text`, `json.loads` that again, and build:

```json
{"activities": [{"listItem": {}, "detail": {}, "splits": {}, "hrZones": []}]}
```

Write to `/home/john/projects/alpharunner.workspace/garmin-staged.json`. The matching `listItem` for each detail/splits/hrZones triple comes from the `list-activities` result (match on `activityId`).

## Step 2 — Ask John for the shoe

`sync.ts` refuses to run without a shoe assignment (or explicit `--no-shoe`) — that guard is deliberate so runs never land shoe-less by accident. Never guess the shoe. Ask John which shoes each new run wore; list active shoes if he needs prompting:

```sql
SELECT id, brand, model, COALESCE(variant,'') FROM alpharunner.shoes WHERE status='active';
```

## Step 3 — Import

From `/home/john/projects/alpharunner.workspace/alpharunner`:

```bash
pnpm db:sync-garmin -- --shoe-id <uuid>        # one shoe for the staged batch
pnpm db:sync-garmin -- --no-shoe               # explicit no-shoe import
pnpm db:sync-garmin:prod -- --shoe-id <uuid>   # production DB
```

Non-running activities in the staged file are filtered automatically. Garmin activity IDs must be numeric strings from the API — UUIDs fail validation by design.

## Step 4 — Verify

```sql
SELECT date, distance_km, workout_intent, garmin_activity_id
FROM alpharunner.runs ORDER BY date DESC LIMIT 5;
```

## Pitfalls

- Run dates in `alpharunner.runs` are John's local (Europe/Stockholm) dates, derived from Garmin `startTimeLocal`. Postgres `CURRENT_DATE` follows the server timezone — for "today/yesterday" queries in the evening or night, resolve the window with `TZ=Europe/Stockholm date` instead of trusting `CURRENT_DATE` blindly.
- The MCP server binds loopback only — run the curls on the VM itself.
- A failed bare `pnpm db:sync-garmin` with the shoe-assignment error is expected behavior, not a bug; supply `--shoe-id` or ask John.
- Voice-transcribed running questions arrive garbled ("what choose was my last run" = which shoes, "watches that I run there today" = what shoes). Resolve likely intent and confirm with John when ambiguous before querying.
- When several runs are pending, shoes may differ per run — stage per-shoe batches or import sequentially rather than blanket-assigning one shoe to all.
