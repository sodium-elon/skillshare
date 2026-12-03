# Reliable coaching handoffs and import verification

## Compact handoff contract

Pass only the assignment and release boundaries; the coaching owner's skills
supply the detailed workflow:

> User authorizes importing <YYYY-MM-DD>, verified/candidate Garmin activity
> <numeric ID>, wearing <exact shoe label>, DB shoe <UUID>. Save the coaching
> analysis and shoe observation in AlphaRunner, verify the complete entry and
> reconcile mileage. Pin date/ID/shoe/user authorization in the active task list
> before compression. Recheck identity and duplicates; do not replace conflicting
> records without approval. Preserve unrelated runs and staging. No speech,
> unrelated configuration changes or deployment. Return run UUID, child/analysis
> counts, actual debrief and cleanup status; report a concrete blocker if stopped.

An explicit user shoe assignment is different from selecting a plausible shoe
from inventory. Preserve that provenance, not merely the UUID.

## Compression-recovery pattern

A worker can exit successfully after asking an unnecessary question because the
preserved task list contains only generic phases and lost the initial identity.
Do not interpret exit 0 as a write. Read its actual final response and query the
canonical database.

If the user already confirmed date/shoe, resume the same session with a compact
confirmation and require the exact identity/authorization to enter the task list.
Do not ask the user again or start a second concurrent importer. If authorization
is truly missing or a conflicting stored row appears, ask only about that gap.

## Progress and delay diagnosis

Correlate the worker process, its output and canonical DB state. An empty output
preview or stale session-message timestamp alone does not prove a hung model;
quiet modes and persistence timing can hide in-flight work. Likewise, generated
scratch-script diffs establish preparation, not execution or import.

Name the proven boundary: authenticated, activity fetched, staging ready, run
inserted, analysis persisted, verified. If none has advanced, inspect the current
operation rather than adding more vague status messages. Do not blame Garmin,
Postgres or microphone routing without evidence. Keep coaching responses concise
when John signals impatience. Accurate sprint analysis remains necessary, but
repeated setup reads and one-off scripting are not substitutes for completion.

## Parent verification after worker completion

1. Read the worker's final answer and concrete handles.
2. Query the exact numeric Garmin ID in `alpharunner.runs` and check confirmed
   date, shoe UUID, distance/duration identity and absence of duplicates.
3. Verify laps and available HR zones; ensure the saved coaching row and the
   correct shoe observation exist. Read back substantive analysis, not just a
   nonzero count or text length.
4. Verify enriched run/lap watts use the named validated stream. Garmin summary
   watts and Stryd developer-field watts are separate lanes; preserve provenance
   in the analysis, remap live descriptors, and do not infer current Stryd CP
   from Garmin FTP alone.
5. Query shoe mileage against `SUM(runs.distance_km)` and check equality.
6. Check cleanup of only the current workflow's staging and scratch artifacts;
   leave unrelated pending staging and canonical seeds alone.
7. Deliver the actual coaching verdict alongside persistence confirmation.

## No narrative or raw health-data archive

This reference stores the failure pattern and recovery procedure, not personal
activity payloads, specific run IDs, task status, telemetry dumps or credentials.
