# Scoped typed-decision clients and evidence-grounded ranking

## Applicability

Use for injected semantic clients, finite identity selection, or observational recommendation systems in a concurrent, file-allowlisted coding task. These are design and testing lessons, not a claim that the originating AlphaRunner implementation was finished.

Read the relevant provider's current API documentation and TypeSafe skill before implementing its wire contract. The direct TypeSafe API and Score docs read during this session specified zero-based Score indices, complete distributions summing to one, and Score as their probability-weighted mean. Recheck live docs for provider/model routing rather than freezing aliases here.

## Vertical tests and honest verification

- Introduce one behavioral tracer bullet, observe its failure, implement just that behavior, then rerun it before proceeding. Several separately named transport behaviors written in one RED batch are not strict one-behavior vertical TDD.
- A missing-module suite failure executes zero assertions: record it as an import/scaffolding RED, not as a behavioral failing-test count. Once the module loads, obtain an assertion-level RED for substantive behavior.
- Keep a small RED/GREEN ledger with command, exit status, executed/pass/fail counts, and the behavior proven. Report warnings separately from assertion results.
- After each production edit, including the last filter or return-shape patch, obtain fresh passing evidence. An earlier green on a simpler implementation cannot verify later changes.
- A final handoff must reflect the latest files and tool results. Never copy an earlier denial summary after resumed implementation. Verification-only authorization does not silently expand into permission for the entire remaining feature.
- When scope is a six-file allowlist, do not add scratch config, helper scripts, dependency changes, or another worker's modules to obtain cleaner output. Prefer the established direct targeted test command.

## Shared contracts and fail-closed parsing

Export discriminated question and answer unions plus a request-to-response async runner. Inject the runner into routing, identity, and recommendation consumers; inject fetch into the HTTP adapter. Type assertions do not validate JSON.

Validate at runtime:

1. A nonempty model and an own answer entry for each consumed question.
2. Matching answer discriminants and finite numeric fields.
3. Noul and confidence in [0, 1].
4. Every expected option/level probability key, no invented keys, finite [0, 1] values, and a documented sum tolerance.
5. Choice membership and consistency with the highest probability; ties are possible.
6. Score level count, zero-based range, and consistency with the weighted mean within a documented rounding tolerance; validate optional legend shape when present.

Consume only answers relevant to the selected branch. Schema validity does not prove identity, suitability, authorization, or physiological effects.

## Bound actual elapsed work

Use one deadline and timer for the complete operation, including fetch, body consumption, validation, and at most one configured fallback. Race the whole operation against expiry, not merely the response-header promise. AbortSignal alone does not bound an injected fetch or body reader that ignores abort.

At expiry, abort transport and reject with a sanitized outage. Before starting fallback, check both signal and deadline; never restart the timeout budget. Clear the timer after completion. Guard against late primary failure starting fallback after timeout.

Test independently: primary success, HTTP failure, thrown network failure, malformed success, fetch that never settles, body that never settles, abort-aware rejection, fallback failure, and primary-plus-fallback sharing the total budget. A stuck primary that exhausts the budget must not start fallback.

## Separate identity from suitability

- Preserve the verbatim user term and provenance.
- Use deterministic full/model/unique-brand names and confirmed aliases first, but validate the candidate pool and explicit model-version/variant conflicts before aliases can bypass them.
- Ambiguity must offer all relevant actual IDs plus no-match and insufficient-identity choices. Never invent IDs, silently omit variants, or force a winner when the option cap is exceeded.
- Require validated confidence, top probability, and top-versus-runner-up margin thresholds. Thresholds are application policy needing evaluation, not universal provider guarantees.
- Inventory proves available identities, not which shoe was worn. Missing terms must not be filled from rotation alone.

For recommendations, independent candidate-local requests can run in parallel, with suitability Score, evidence-strength Score, and explicit contraindication/request-mismatch Nouls batched inside each request. Code must exclude inactive, unresearchable, and known incompatible candidates; merely asking the model about exclusions is not enforcement. Return insufficient-evidence cases explicitly rather than ranking every answer.

Require sourced curated metadata from the application's canonical records, not a hardcoded product shortlist. Match personal observations by surface, pace band, and power-source provenance before aggregation; unknown conditions must not match merely because both sides say unknown. Keep missing comfort null/absent, not zero or inferred. Deduplicate repeated observations before counting support.

Choice probabilities compare alternatives; they are not 100-point product grades. Score positions are rubric ranking signals, not physiological probabilities. Observational pace/power differences do not establish causal or medical benefits. Deterministic evidence limits should prevent a syntactically valid high Score from claiming personal support absent from the supplied history.

## Branch-specific composition and live replays

Jev belongs in the fast semantic front door, including selecting the appropriate factual-lookup handler. Ordinary code owns exact retrieval, arithmetic and effects. Do not mistake keeping calculations deterministic for excluding Jev from classification. Consult the live [use-case map](https://docs.typesafe.ai/concepts/use-case-map) and [speculative fan-out](https://docs.typesafe.ai/patterns/fan-out.md) guidance.

A useful routing contract retains the raw analysis-intent probability and exposes a separate derived `analysisRequested: boolean | null`:

- `analyze_run` / `compare_runs`: analysis is established by the action; do not apply a second uncertainty veto from a duplicate analysis Noul.
- `shoe_recommendation` / `correct_run_shoe`: the run-analysis Noul is irrelevant to execution of this branch.
- `import_run`: analysis intent distinguishes import-only from import-plus-analysis; an ambiguous answer remains null/review-needed without discarding the recognized import action.
- Uncertain operation confidence, close alternatives and unknown actions retain their existing safeguards. Never globally lower thresholds just to eliminate review prompts.

Regression inputs can reproduce a decisive analysis Choice with an analysis Noul of 0.77, or a decisive recommendation Choice with an irrelevant analysis Noul of 0.24. Assert both raw values are retained and the relevant derived flags permit the correct branch. Also test that weak primary-operation confidence still requires review and that classification never confirms or executes a mutation.

For live evaluation:

1. Recover available historical context before asking the user to repeat it. Label reconstructed instructions hypothetical, not verbatim historical quotes.
2. Pin the original request date/year/timezone; do not reinterpret historical "yesterday" relative to the replay clock.
3. Run routing and identity-selection handlers only. Do not confirm tasks, import, correct records or reuse historical consent as current authorization.
4. Include negative contrasts: analysis versus import, future recommendation versus worn-shoe assignment, correction versus reimport, exact versus phonetic identity, and unsupported variants versus no-match.
5. Capture actual typed outputs and elapsed times. CLI startup, database access and network time make end-to-end timings different from model-only latency.
6. Distinguish model misunderstanding from correct model judgments combined incorrectly by code. Mocked contracts alone cannot prove live semantic behavior; live routing alone cannot prove mutation safety.

Keep incomplete implementation, current passing verification and live semantic evaluation as separate evidence levels. Older test counts or unfinished handoffs are not durable capabilities or permanent blockers.
