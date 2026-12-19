---
name: health-data-coaching
description: "Maintain local health/running datasets and turn wearable data (Garmin, sleep, HRV, activities) into practical coaching, trend analysis, and software-maintainable SQLite/files."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [health-data, running, garmin, sqlite, coaching, cron, wearable-data]
    related_skills: [autonomous-vm-development, jupyter-live-kernel]
---

# Health Data Coaching

## Overview

Use this skill when John asks for help with running progress, wearable/fitness data, Garmin ingestion, local health databases, training analysis, or tooling around those datasets.

The default posture: keep data durable, boring, local, and queryable. Use the agent for analysis and coaching; use deterministic scripts and SQLite/files for ingestion and storage. Do not turn profile memory into a landfill of raw activity data.

## When to Use

Use this skill for:

- Reading or designing a local Garmin/running/health SQLite database.
- Building or maintaining Garmin ingestion scripts.
- Creating weekly/monthly running progress summaries.
- Coaching around running consistency, training load, recovery, injury risk, and goals.
- Building dashboards/APIs/tools over local health data.
- Scheduling recurring health-data sync or reporting jobs.

Do not use this skill for:

- General sports trivia with no personal data or training plan.
- Medical diagnosis. Be practical about training risk, but tell John to use a clinician for medical questions.
- Raw credential handling in chat or memory.

## Architecture Pattern

Separate responsibilities:

- A domain profile such as `sports` interprets running progress and coaching.
- A narrow ingestion job/profile such as `sports-ingest` can sync Garmin data.
- `coder` may inspect, build, or maintain scripts/dashboards/APIs around the same database.

Recommended durable root (generic pattern for a fresh machine — on John's VM this SQLite root does NOT exist; the real store is AlphaRunner Postgres, see the Live Run Sync section and `references/alpharunner-postgres.md`):

```text
/home/john/agent-state/health/
  garmin.sqlite
  garmin-sync/
    sync_garmin.py
    README.md
  reports/
    weekly-running.md
```

Keep raw measurements, activity history, sleep, HRV, steps, and training-load records in SQLite or files. Hermes memory should only store compact stable facts such as data location, goals, preferences, injury constraints, and recurring caveats.

## SQLite Shape

A practical starting schema:

```text
activities
  id
  source
  garmin_activity_id
  activity_type
  start_time
  duration_seconds
  distance_meters
  avg_hr
  max_hr
  avg_pace_sec_per_km
  elevation_gain_m
  training_effect
  raw_json

daily_metrics
  date
  resting_hr
  hrv
  sleep_seconds
  body_battery
  steps
  raw_json

sync_state
  key
  value
```

Normalize the metrics needed for common queries, but keep `raw_json` so future analysis can recover fields the first schema did not anticipate.

## Garmin Ingestion Rules

1. Keep credentials out of Hermes memory and out of project memory. Use the relevant profile `.env`, a token cache, or a local auth file with restrictive permissions.
2. Prefer deterministic ingestion scripts over LLM-driven row insertion.
3. Make sync idempotent: use Garmin activity IDs or timestamps as unique keys.
4. Store last successful sync state in the database or a state file.
5. Log failures clearly. Silent success is fine; silent failure is trash.
6. Let the agent summarize and coach after ingestion; do not make the LLM responsible for data correctness.
7. When a Python Garmin client crashes below application code or shows mixed-minor packages, follow `references/garmin-python-runtime-recovery.md`: isolate system vs project vs Hermes runtimes, repair package-owned files, rebuild from a uv Python pin and frozen lock, then prove the environment can be recreated and authenticated twice.
8. Discover the actual active transport and credential boundary before proposing authentication maintenance. The current Personal API uses bounded on-demand bearer acquisition/renewal, not browser/password/MFA login or proactive legacy-session refresh. Activity-specific HTTP 404 with successful authenticated summary/download reads is not an authentication diagnosis. Historical watchdog procedures apply only to an explicitly retained legacy backend; they must never revive retired recovery paths for the current consumer.

## Coaching Analysis Checklist

When producing a running-progress answer, inspect or compute:

- Last 7/14/28 days of running volume and frequency.
- Long run trend and whether it is progressing sanely.
- Easy/hard distribution if heart rate or workout labels are available.
- Acute jumps in distance, intensity, elevation, or frequency.
- Recovery signals: sleep, resting HR, HRV, body battery if available.
- Injury-risk flags: spikes, monotony, insufficient rest, too many hard efforts.
- One or two concrete next adjustments, not a motivational poster.

## Proving useful AI judgment on historical data

When John asks to "prove it is good" or repeats that he is still waiting for a meaningful test, demonstrate evidence-supported domain behavior—not another successful route selection, confident label, or passing software test suite. State precisely which layer a test verifies: routing, semantic judgment, safeguard behavior, or completed coaching workflow.

1. Choose an actual historical case where interpretation matters; define expected judgments and downstream behavior from source evidence before calling the model. Use the real Sportscoach and its existing handlers for coaching; tooling maintenance is separate ownership.
2. Retrieve current identities and raw evidence read-only. Keep original user feedback, prescribed context, device assessments, measurements and generated prose distinct. Do not present a newly written replay request as a verbatim historical user message.
3. Test a supported interpretation alongside a misleading/unsupported claim and a genuinely missing-evidence case. Hypothetical claims are explicitly labelled test inputs, never saved as user testimony or used to authorize writes.
4. Code owns measurements, arithmetic and known structural rules. Jev supplies bounded semantic judgments; the specialist owns the explanation. Compare the actual result with the predeclared expectation and show what useful behavior changes because of the judgment.
5. Provide real source-backed intent when judging intent match; when it is absent, expect unknown. Do not manufacture intent or calibration, tune prompts/thresholds after seeing a result just to obtain a pass, or substitute Garmin's compliance score for independent target verification.
6. Preserve raw probabilities, confidence and review gates. A correct abstention proves a safeguard, not strong positive coaching performance. A failed or uncertain case stays reported as such; one confident example is not an accuracy benchmark.
7. Give one compact expected-versus-observed result with supporting evidence and the actual consumer behavior. Avoid repeated routing-only demonstrations after the user has rejected them as insufficient.

See `references/historical-ai-verification.md` for historical replay design, branch-specific uncertainty, evidence traps and isolated PostgreSQL verification.

## Reporting Style

Keep reports direct and useful:

```text
Summary:
- ...

Trend:
- ...

Risk:
- ...

Next adjustment:
- ...
```

Be blunt about overtraining, inconsistency, or silly training decisions. Do not over-medicalize. Do not bury the recommendation under charts unless John asked for charts.

### Time windows and speed claims

For John's running questions, interpret **"last week" as the rolling 7-day window ending today** unless he explicitly says "previous calendar week" or supplies dates. State the resolved date range in the answer. Never silently switch between rolling and calendar weeks during a follow-up.

For **"fastest run,"** default to the lowest average pace across the selected runs. Distinguish that from fastest split/best pace when relevant. Query and show the rows that support the ranking; independently calculate or format pace rather than trusting plausible coaching prose.

## Live Database vs Seed Snapshot

When a health/training project has both a live database and an import seed, declare one authority instead of letting them drift:

1. Use the seed to bootstrap missing rows.
2. Once a mutable domain row exists, treat the live database as canonical for mileage, status, observations, notes, and accepted specification corrections.
3. Make routine seed reruns preserve existing mutable rows; destructive seed-to-live replacement must be an explicit separate operation.
4. After accepting a researched metadata change, update the live row with provenance and synchronize the seed snapshot for disaster recovery.
5. Verify exact seed/live parity across the intended canonical fields, but do not run a broadly destructive import against the live health database merely to test one preservation branch.
6. When concurrent audits edit the same rows, compare live values, timestamps, seed values, and provenance notes before reconciling. Never leave a field contradicting its own note.

Prefer defensible non-null specifications over nulls, but retain null when evidence is genuinely unreliable. Qualify nominal versus measured stack, sample-size-dependent weight, and pair-specific versus generic manufacturer values.

See `references/live-db-seed-consistency.md` for the importer policy, TDD regression pattern, concurrent-edit checks, parity fields, and AlphaRunner example boundary.

## Live Run Sync: AlphaRunner

John's actual running data lives in AlphaRunner Postgres (workspace `/home/john/projects/alpharunner.workspace/`). The canonical Garmin transport is now the pinned CLI, not the retired MCP. When John asks to "sync my runs" or about specific recent runs/shoes:

1. Read `/home/john/.hermes/profiles/sportscoach/skills/alpharunner-garmin-run-import/SKILL.md` and the source-owned `sportscoach-decisions` skill for the current owner workflow. Routine imports use the fixed `coach` CLI: preserve the genuine request receipt and exact date/activity/shoe, prepare and inspect the task, retain its actual scope-linked authorization, then execute `import-task` with real coach-reviewed analysis and require transactional read-back with `verified:true`. Do not replace this with direct `db:sync-garmin`, scratch SQL, a parallel import worker, or a fresh confirmation for already-confirmed scope. The pinned Garmin CLI is a transport underneath that adapter; bounded engineering probes must explicitly supply the protected env-file and existing token store. A parent's parsed credentials do not authenticate a fresh subprocess. Direct staging is for an explicitly scoped transport diagnosis, not an alternate routine import workflow. The older MCP reference is historical; preserve unrelated pending staging and remove only this workflow's temporary artifacts after verification.
2. Query the live DB for run facts; never answer from memory. Resolve "today/yesterday" windows in Europe/Stockholm time, not the DB server timezone. Also run `date` first in long conversations — they cross midnight, and evening runs can be dated the next day.
3. Voice questions about runs arrive garbled ("what choose was my last run" = which shoes) — resolve intent, confirm when ambiguous, then query.
4. Prefer the current Sportscoach `coach` CLI for routine facts and operations; use `coach --help` for its actual contract and `coach run-summary --date YYYY-MM-DD` for a factual run lookup. Do not introspect schemas, create scratch scripts or fetch FIT merely to answer a simple factual question. If maintenance genuinely requires direct SQL, inspect `information_schema.columns` first (schema `alpharunner`); real names include `duration_seconds` and `split_distance_m`. Connection details and deeper maintenance recipes: `references/alpharunner-postgres.md`.
5. For post-run analysis, follow the sportscoach `running-coaching` skill (read from `~/.hermes/profiles/sportscoach/skills/`): analyze actual workout structure, validated power, laps and mechanics; write normalized `coaching_notes` and appropriate `shoe_observations`; query them back and reconcile shoe mileage. Staging is transport, not canonical health storage. Remove staging/scratch artifacts created by this workflow after successful verification; preserve unrelated pre-existing staging and canonical seed inputs.

## Running-import ownership: real Sportscoach, not a routine generic worker

`here is for running coach: <date> <shoe>` routes to the real Sportscoach
profile with its own tools, skills and credentials. Routine import and coaching
stay in the main Sportscoach turn using the fixed coach CLI; do not delegate
routine ingestion to a generic worker merely to return an acknowledgment.
Sportscoach delivers the verified final result or an explicit failure. Missing
skill paths or Garmin failures are diagnosed at the source, not bypassed with
scratch import scripts or a second token store.

John expects prompt import plus a delivered analysis, not repeated confirmation
or vague background updates. Reuse deterministic helpers and preserve the
original request, explicit date/shoe and durable authorization. The following
handoff safeguards apply only to genuinely exceptional, explicitly scoped work:

- Pass the confirmed date, activity ID (candidate vs verified distinguished),
  shoe label/UUID, authorized writes and requested analysis to the coaching owner.
  Inventory is not evidence of the shoe worn; John's explicit assignment IS.
- Pin those identity facts and the user's authorization in the worker's active
  task list before long reads or compression. "Verify/analyze/import" alone
  does not preserve the assignment. Keep the handoff short and self-contained;
  load the owner skills rather than copying their entire checklist into it.
- Inspect actual work repetitions for sprints; do not grade kilometre averages
  as sprint repetitions. Reuse helpers and retrieve the context needed for the
  verdict without endless preparatory scaffolding.
- Exit code 0 means the worker ended, not that the import succeeded. Read its
  final response, then independently query the exact run, shoe, child counts,
  saved analysis and reconciled mileage before claiming completion.
- If compression lost an already-confirmed date/shoe, resume once with explicit
  authorization pinned instead of asking John again. If progress remains unclear,
  inspect the real boundary; avoid duplicate import workers, silent changes of
  coaching owner, or repeated "still working" updates.
- Report handoff accepted, telemetry fetched, imported, analysis saved and verified
  as distinct stages. When delayed, give the observed stage and missing result
  in one short update—not preparation dressed up as completed work.

See `references/coaching-handoffs-and-verification.md` for the compact handoff,
compaction recovery and independent query-back checklist.

## Official Garmin Personal API evaluation

For Garmin transport changes, inventory consumers, credential stores, active authentication watchdogs and ingestion schedules separately. A healthy MCP watchdog is not proof of a separately authenticated CLI, and keeping authentication alive is not the same as syncing the wearable or prefetching activities. Preserve current jobs until consumer parity is verified; distinguish documentation coverage, authentication, data parity, integration and freshness in the verdict.

### From investigation to an authorized replacement

When John explicitly says to retire legacy authentication and proceed with token-based replacement, treat that as an implementation directive—not another invitation to offer an optional backend or repeat hypothetical benefits. Implement and verify the replacement, then perform the exact authorized retirement once release prerequisites are met. Do not ask the same integration question again or silently retain browser/password/email-MFA fallback. Existing GitHub approval gates still apply; publish the complete tested candidate and identify the exact remaining approval rather than suggesting the technical direction is still undecided.

Preserving a CLI interface/staging contract does not mean pretending every old capability exists in the new API. Preserve command names and valid data shapes where possible; return explicit unsupported-capability errors or missing-evidence context where necessary. Never fill unavailable plan/readiness data with zeros, treat missing access as proof of no plan, or fabricate lap/zone data to make staging pass. Update executable consumers and canonical coaching/auth guidance together so agents cannot revive retired recovery directions. Audit root and importer READMEs plus linked compatibility scripts, not only the main skill: reachable operational documentation can still instruct browser/MCP recovery after the primary workflow is fixed.

Complete retirement includes the knowledge-distribution contract, not only authentication code. Audit runtime-generated mandatory reference catalogs, installer required-file checks, managed manifests and installer tests: each can keep removed workflows alive. Curate current domain evidence rather than renaming old documents. Test that obsolete managed files are removed only when their hashes match the prior manifest, local edits block the full preflight, and unmanaged research survives. Reconcile stale manifest ownership against immutable released bytes and a verified backup; preserve reviewed installed-only knowledge in canonical source before installation. After release, verify the real profile skill loader loads current references and rejects deleted paths. Installed files do not erase text already loaded in an existing conversation.

Prove credential propagation at every process boundary. A parent application's parsed env-file values do not automatically reach its CLI subprocess. Pass the protected env-file path explicitly or inject a narrowly scoped child environment; never put the key itself in argv. Test the actual gateway, compatibility wrappers and ordinary fresh CLI processes, not only an in-process monkeypatch experiment.

When John challenges an authentication result or provides an active-key screenshot, investigate the request and credential-loading path before proposing key replacement or handing verification back to him. A repeated HTTP status is not a root-cause diagnosis. A screenshot showing active status proves that status, not the hidden key's equality with a saved value. Report these evidence boundaries without arguing or implying that John's credential is wrong. Never request a secret in chat, rotate/delete a key as a diagnostic shortcut, or repeat identical failing calls without a new hypothesis.

See `references/garmin-api-migration-verification.md` for safe credential probing, active-key/request mismatch troubleshooting, embedded OpenAPI extraction, the consumer parity matrix and cutover acceptance gates.

Garmin now documents a Personal API at `https://developer.garmin.com/gc-developer-program/personal/personal-api/`, with authentication details under `personal-faq/` and endpoint contracts under `swagger-docs/`. Recheck those live sources before evaluating migration; do not assume unofficial Garmin session maintenance is the only option.

- Exchange the personal API key with `POST https://personal.connectapi.garmin.com/personalapitoken-service/personal-api/personal-api-key/token`, header `Authorization: ApiKey <key>` (no literal square brackets). The endpoint returns the bearer token as **text/plain**, not a JSON object. Do not force `Accept: application/json`: a valid key then receives HTTP 406. Omit Accept/use `*/*`, and parse the plain-text body without printing or persisting it. Access tokens last 24 hours or until key expiry; no refresh tokens. New access tokens can be obtained on demand. Keys have a user-selected expiry and still need rotation.
- Keep existing keepalive/prewarm jobs unchanged until authentication, required data coverage and consumer parity are proven. A 401 from token exchange is an authentication blocker, not evidence that no activities exist. Never print the key or persist bearer tokens in reports.
- Swagger is a client-rendered page with its OpenAPI JSON embedded in the page's component JavaScript bundle. If text extraction misses it, retrieve the referenced component bundle and extract its literal JSON spec, without executing the remote bundle.
- The documented surface includes activity list/summary, original activity file download, sleep, HRV and wellness summaries. Do not assume parity with CLI `/details`, `/splits`, `/hrTimeInZones`, training-readiness, calendar or workout-write operations; check the current spec. FIT-derived replacements require actual lap, developer-field/Stryd, timestamp and power-source verification, not a summary-only smoke test.

### Summary works but detailed telemetry fails

An activity-specific HTTP 404 is not a diagnosis of bad credentials, a missing run or delayed synchronization. Compare the same activity's authenticated summary, required record-series call and supported original download, then inspect the actual consumer/transport seam. Fix incompatible retrieval without weakening mandatory evidence gates. For a FIT-backed repair, prove UTC timestamps, native/developer attribution, scaling, missingness, immutable metadata and bounded output through the real packaged consumer. A developer descriptor or zero-valued series does not override the runner's report that a sensor was not used. Preserve confirmed task/date/shoe authorization; transport engineering is not permission to import or write coaching.

See `references/garmin-fit-transport-repair.md` for the diagnostic ladder, FIT normalization/security regressions, private full-record oracle comparison and candidate-versus-live release proof.

## Pitfalls

- Test runs can emit source-map/teardown diagnostics. Capture actual test totals and exit status, inspect unexpected errors, and distinguish known teardown noise from failures. Do not assume every run emits these messages or blanket-ignore exceptions because some tests passed.
- AlphaRunner has a TypeSafe note-intelligence module at
  `src/lib/note-intelligence.ts` that turns free-text `runs.notes` into typed
  judgments (runType choice, injuryRisk noul with 0.6 flag threshold, enjoyment
  score); key is `TYPESAFE_API_KEY` in `env-profiles/local.env`. Library-only for
  now — not wired into the UI. See the `typesafe-ai` skill for the client pattern.
- Do not let a stale seed overwrite live mileage, status, observations, notes, or researched specifications merely because an import command is described as “re-runnable.”
- Do not save activity rows, weekly totals, or Garmin credential details into Hermes memory.
- Do not claim Garmin sync succeeded unless a script/database check actually verified it.
- Do not interpret missing data as zero activity; distinguish "no rows" from "zero value".
- Do not let `coder` own coaching conclusions just because it can read the database. `coder` maintains tooling; `sports` owns training interpretation.
- Do not duplicate the same data in project memories and health directories. Link to the source of truth.

## Verification Checklist

- [ ] Database path and table existence checked before analysis.
- [ ] Queries distinguish missing data from zero values.
- [ ] Ingestion script is idempotent or has a clear dedup key.
- [ ] Credentials/tokens are not written to memory or markdown notes.
- [ ] Coaching answer includes trend, risk, and next adjustment.
