# Consumer-wiring vertical TDD for typed analysis preflights

## Trigger

Integrating a verified standalone typed-decision concept into an existing service handler, especially in a shared dirty checkout with parent-owned documentation/deployment.

## Smallest complete tracer bullet

1. Inspect existing source, tests, package commands and initial dirty state. Preserve other workers' edits; do not invent the checkout location.
2. Assert at the actual consumer: invoke the service/command and inspect both returned payload and injected runner request. A helper-only test misses broken wiring.
3. Observe behavioral RED (e.g. returned `analysisBrief` absent), not merely a missing import.
4. Implement the entire minimal path in one coherent patch: request builder, combined batch, response parser, service propagation, fixture adaptation. Preserve the old public classifier wrapper if other callers depend on it.
5. Run the new test and existing consumer regressions. Then expand one behavior at a time.
6. After the last production patch, run the canonical requested suite and typecheck. Budget for these from the outset.

Extracting a pure request builder and pure response parser from an existing classifier allows the service to batch new independent investigation questions with existing workout questions, without a second serial inference. Keep public behavior covered by existing tests.

## Evidence composition patterns

- Project known provider shapes into named bounded fields; do not send large sleep/per-second telemetry merely because it was fetched.
- Scope readiness to the target date and wakeup context. Post-exercise readiness is not a substitute. Preserve explicit nulls and source paths.
- Gate recovery-review assertions on both source presence and the supporting judgment. Independent priority Choice and recovery Noul can disagree; retain raw answers and label unsupported priority as a hypothesis.
- Fetch optional repository context alongside provider evidence. `Promise.allSettled` can preserve successful current-identity or history reads independently. Return bounded absence/status, not raw DB error details.
- Read current mutable shoe identity fresh. Retain an explicit missing/not-found state for an unimported run; never infer the worn shoe from ranking or history.
- Bound history to preceding days, running types and valid measurements; exclude same-day/future distractors and deduplicate run IDs. Preserve source IDs for totals. Unavailable history must not be represented as observed zero load.
- A split comparator distribution may justify a bounded top-two retrieval shortlist. Mark it retrieval-only; history watts require detailed provenance validation and cannot support causal shoe-economy claims.
- Fixed mandatory sources are independent of optional reference relevance. Keep unavailable mandatory sources visible as gaps, and do not let optional uncertainty suppress symptoms or validated-power guidance.
- Existing generic decision fixtures must support every newly requested primitive and valid no-match options. Adapt fixture shape without deleting its original date/plan assertions.

## Budget and partial-state failure

In the AlphaRunner analysis-brief session, early service slices passed, but adding required reference fields to `AnalysisContext` before finishing service construction and returned reference propagation left the final patch unverified and likely type-invalid when tool execution ended. Earlier passing counts did not cover that patch. This is a workflow failure, not evidence that the reference integration works.

Prevent it by treating each required type expansion and all its real consumers as one indivisible GREEN patch. Batch independent reads and use coherent multi-file edits instead of many import/line-level calls. Do not start another slice without enough budget for its GREEN and final gates.

If interrupted, report the last verified command separately from current patch status, identify unwired consumers, and state that canonical tests/live evaluation remain undone. Do not call it ready for the parent's probes.

## Verification boundary

Injected runner plus SQL-executor fixtures verify composition, contracts, filtering and propagation—not live semantic accuracy or real Postgres query execution. A source-availability test reading parent-owned files also depends on that source set; do not silently claim packaged deployment availability. Parent ownership of docs/install/live probes does not excuse incomplete app wiring or missing canonical app tests.
