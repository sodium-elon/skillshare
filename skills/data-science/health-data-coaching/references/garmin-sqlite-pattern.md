# Garmin SQLite Reference Pattern

Use this as a concise design note when maintaining local Garmin/running data for John.

## Recommended filesystem layout

```text
/home/john/agent-state/health/
  garmin.sqlite
  garmin-sync/
    sync_garmin.py
    README.md
  reports/
    weekly-running.md
```

## Responsibilities

- `sports`: interprets training, progress, recovery, and risk.
- `sports-ingest` or cron/no-agent job: runs deterministic Garmin sync.
- `coder`: maintains ingestion scripts, dashboards, APIs, database migrations, and analysis tooling.

All profiles can read the same local files when using the local terminal backend. Profiles are identity/state separation, not filesystem sandboxes.

## Minimal database tables

```sql
CREATE TABLE IF NOT EXISTS activities (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  source TEXT NOT NULL DEFAULT 'garmin',
  garmin_activity_id TEXT UNIQUE,
  activity_type TEXT,
  start_time TEXT NOT NULL,
  duration_seconds INTEGER,
  distance_meters REAL,
  avg_hr REAL,
  max_hr REAL,
  avg_pace_sec_per_km REAL,
  elevation_gain_m REAL,
  training_effect REAL,
  raw_json TEXT
);

CREATE TABLE IF NOT EXISTS daily_metrics (
  date TEXT PRIMARY KEY,
  resting_hr REAL,
  hrv REAL,
  sleep_seconds INTEGER,
  body_battery REAL,
  steps INTEGER,
  raw_json TEXT
);

CREATE TABLE IF NOT EXISTS sync_state (
  key TEXT PRIMARY KEY,
  value TEXT NOT NULL
);
```

## Sync behavior

- Upsert by `garmin_activity_id` for activities.
- Upsert by `date` for daily metrics.
- Store raw JSON to preserve provider-specific fields.
- Record `last_successful_sync` and any API cursor/window in `sync_state`.
- If a sync script has no new rows, it should still update or log a clear successful check.
- A watchdog-style cron/no-agent job should stay quiet on success and alert on errors.

## Privacy and memory

Never store Garmin credentials, tokens, activity histories, or raw metrics in Hermes memory. Memory may store only compact durable index facts such as where the database lives and stable training preferences/constraints.
