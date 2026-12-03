# AlphaRunner Postgres — John's canonical training DB

Verified 2026-08-17 by introspection. Query this before anything else for shoe, run, and coaching questions.

## Connection

```bash
cd /home/john/projects/alpharunner.workspace/alpharunner
export HOME=/home/john PATH="$HOME/.local/bin:$PATH"
pnpm dotenv -e ../env-profiles/local.env -- tsx -e "import postgres from 'postgres'; const sql=postgres(process.env.DATABASE_URL!); (async () => { /* ... */ await sql.end(); })()"
```

## Tables (7 total — no power_zone_distributions)

- `runs`: id, date, activity_type, distance_km, duration_seconds, avg_pace_sec_per_km, best_pace_sec_per_km, avg_hr, max_hr, avg_cadence, max_cadence, avg_power_w, max_power_w, avg_stride_length_m, vertical_ratio_pct, vertical_oscillation_cm, avg_ground_contact_ms, elevation_gain_m, aerobic_te, anaerobic_te, stamina_start_pct, stamina_end_pct, workout_intent, rpe, garmin_activity_id, shoe_id, notes
- `run_laps`: run_id, lap_index, lap_type, start_distance_m, end_distance_m, start_elapsed_s, end_elapsed_s, split_distance_m, split_duration_s, pace_sec_km, avg_cadence, max_cadence, avg_stride_length_m, avg_hr, max_hr, avg_power_w, max_power_w, avg_ground_contact_ms, avg_vertical_oscillation_cm, avg_vertical_ratio_pct, elevation_gain_m, elevation_loss_m, start/end lat/lng
- `hr_zone_distributions`: run_id, zone_type ('garmin_hr'), zone_number, duration_seconds, pct_of_run
- `coaching_notes`: run_id, effort_label, intent_match, hr_reliability, key_positive, key_concern, recommendation
- `shoe_observations`: run_id, shoe_id, cadence_effect, pace_effect, mechanics_quality, comfort (INTEGER 1–5), terrain_fit, notes
- `shoes`: id, brand, model, variant, status

Shoe questions: `runs r LEFT JOIN shoes s ON r.shoe_id = s.id`. Shoe-mileage questions: SUM(distance_km) GROUP BY shoe with status filter.

## Pitfalls

- Introspect before querying: guess column names and Postgres throws 42703. Names are full words — `duration_seconds` not `duration_s`, `split_distance_m` not `distance_m`. When unsure: `SELECT column_name FROM information_schema.columns WHERE table_schema='alpharunner' AND table_name='...'`.
- Dates are DATE-typed at UTC midnight. Run `date` first and resolve "today/yesterday" against the actual current date — long conversations cross midnight UTC, and an evening run can be dated the next day.
- Garmin HR zone stamps are shifted (Z5 floor ~169 bpm vs actual LT 180). Classify intensity by power/mechanics, not Garmin HR zone percentages. FTP 373 W as of 2026-08-15: Z2 ceiling 300 W.
- Complex inserts/updates: write a one-shot `.ts` script under `alpharunner/tmp/` named with the numeric Garmin activity ID, run it, verify by querying the row back, then delete the script. Inline `tsx -e` gets unwieldy fast.
- Postgres v3 driver has NO `.query()` method — `sql.query(...)` throws `TypeError: sql.query is not a function`. Query either via drizzle over the client (`const db = drizzle(client, {schema})` then `db.select()...` with `eq`/`desc` from drizzle-orm) or via the driver's SQL template-string form (`` await sql`select ...` ``). Both proven; drizzle is what the sync scripts use.
- Inline `tsx -e` with top-level `await` fails with `Top-level await is currently not supported with the "cjs" output format`. Use a one-shot `.ts` file under `alpharunner/tmp/` instead of `tsx -e` for any multi-statement or awaited query.
- Cleanup scope is workflow artifacts under `alpharunner/` and `alpharunner/tmp/` only. `/home/john/projects/alpharunner.workspace/garmin-staged.json` is the sync flow's persistent default staging file — leave it in place.
- Coaching-note label conventions live in the sportscoach `running-coaching` skill; observed effort_label values include sprint_interval, steady, base, easy, recovery_aerobic, tempo.

## Verification

`pnpm test:run` (vitest) is the repo's suite. Benign teardown noise on this repo: `ReferenceError: module is not defined` / `exports is not defined` and `close timed out after 10000ms` from the Vite module-runner after the summary — tests still pass and exit code is 0. Judge by the test-file summary and exit code, not stderr chatter.

Vitest is transpile-only: green tests do NOT prove type-safety. After adding/modifying a `.ts` file, also run `pnpm exec tsc --noEmit` and grep the output for the file path. Real catch this way: a Cartesian `RawAnswer` discriminated union (`.choice`/`.noul`/`.score` accessed on a union type) passed vitest green but failed `tsc`. Run both before claiming a change verified; `tsc` catches what the suite silently passes.
