# Historical AI verification: useful judgments, not route demos

## Choose the layer before the case

- Routing: correct handler selection and branch-relevant uncertainty. This says nothing by itself about coaching quality.
- Domain judgment: interpretation or claim support agrees with independently established source evidence.
- Safeguard: missing/ambiguous evidence causes appropriate abstention and blocks unsafe persistence.
- End-to-end coaching: the real specialist consumes verified judgments, explains supported conclusions and completes the requested read-only or authorized-write workflow.

For a request to prove useful coaching judgment, route-only success is insufficient. Fixing an auxiliary review veto makes the right workflow reachable; it does not improve the domain model's inference by itself.

## Predeclare a bounded historical test

Use current run IDs/dates/shoe assignment and actual telemetry via existing Sportscoach handlers. Establish the expected behavior before inference, independently of the model's answer. Keep generated historical notes out of the ground truth unless independently checked.

A compact test set:

| Case | Expected consumer behavior |
| --- | --- |
| Evidence supports a narrow interpretation | Accept only if the relevant judgment passes the existing policy; specialist explains source support |
| Tempting claim contradicts evidence or exceeds its scope | Reject/qualify that claim; retain the original evidence |
| Required intent, calibration or observation is absent | Unknown/review; no invented facts or unauthorized write |

Record source provenance, exact state/questions, model/version, raw answers, predeclared expectations and resulting consumer action. Store private artifacts outside committed source; do not retain credentials or raw personal datasets in skills. Keep sanitized regression fixtures in the project when implementing a fix. Separate historical source data from hypothetical request wording and hypothetical claims.

Useful replay shape: existing `coach run-summary --date <date>`, then `coach analyze-run --activity-id <actual ID> --date <date>` for substantive telemetry interpretation. Supply `--user-intent` or `--note` only when justified by the real source, not to force a more decisive verdict. No import or correction confirmation is needed for these read-only calls.

## Evidence traps worth testing

- Garmin auto-laps marked `INTERVAL` do not independently prove hard repetitions. Use measured durations, pace/power pattern, work/recovery markers and the code-owned structure result.
- Normalized user-entered Garmin RPE is not algorithmic training effect. General watch feel is not shoe comfort or a current pain report.
- A device compliance score is an attributed device assessment, not independent verification of every prescribed target.
- Missing dated critical-power/zone calibration stays missing. Do not invent zones or causal fitness/efficiency gains from absolute watts, half-to-half changes or two different shoes.
- Current shoe assignment outranks stale coaching prose, but changing that assignment does not retroactively validate a new shoe-dependent analysis.

An observed test shape illustrates the distinction: a real continuous Recovery run had stable pace/power, low normalized user RPE and generic `INTERVAL` split labels. Jev favored easy effort but returned low Choice confidence, unknown intent without supplied intent and `needsReview:true`. This demonstrates conservative gating, not a successful autonomous coaching verdict. Requery source evidence before reproducing; do not treat this historical outcome as a permanent model limitation.

## Speculative fan-out: consume only relevant uncertainty

Preserve primary operation probability/confidence/margin checks and the raw auxiliary judgment. A decisive analysis/comparison route already requests analysis; unrelated branches should not be vetoed by uncertainty in an unused analysis-intent Noul. Import may need that auxiliary answer to distinguish import-only from import-plus-analysis, so uncertainty can still require clarification there. Classifier confidence never authorizes persistence.

Regression cases should independently cover primary low probability, low confidence, insufficient margin, relevant auxiliary uncertainty, irrelevant auxiliary uncertainty and configured cutoff boundaries. Predeclare checks; do not lower thresholds to make a live demonstration pass.

## PostgreSQL integration verification without production mutations

Fake SQL tests cannot validate every PostgreSQL type, transaction or constraint behavior. For write-handler code changes, exercise the real driver against synthetic fixtures in an isolated test database or session-local temporary tables.

If using temporary tables, schema-qualified production queries must be redirected by a narrowly scoped test adapter to the temporary schema; changing search_path alone does not redirect explicitly qualified names. Audit every write target, trigger and default. Do not leave defaults connected to production sequences or invoke production-side effects. Use one connection for the fixture and transaction lifetime; create no copied production rows and close the connection in finally.

Verify successful mutation/readback, injected readback failure with rollback, stale scope rejected before writes, and idempotent no-op preserving outstanding review flags. For shoe correction, also compare original metrics/user notes/laps/zones, both shoe mileages, historical observation identity/provenance and the persistent coaching-review warning. A hypothetical replay or old import approval is never correction authorization.

PostgreSQL polymorphic functions such as concat_ws can require explicit text casts on bound provenance/review parameters (`$n::text`). Retain a real-driver regression rather than relying only on permissive fake SQL responses. Keep the reusable verification script in the project and execute it; do not claim success from writing it.

## Report scope honestly

Show expected versus observed, relevant raw judgments, evidence and actual consumer action. Report failing/uncertain cases without recasting abstention as positive domain performance. Software tests, database integration tests and routing reviews prove different layers. An implementation worker's summary is not independent review; a routing reviewer has not reviewed the correction implementation. Read full delegated results and independently execute any incomplete verification before accepting the change.
