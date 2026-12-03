# Live semantic-routing replays and verification

## Principle and source

John corrected an overbroad instruction banning Jev from factual-request workflows. The intended split is: Jev judges meaning and selects the fast path; code retrieves/calculates/executes; the domain expert reasons and explains when needed. A factual answer does not eliminate the preceding semantic routing problem. Conversely, an already selected command needs no new intent inference.

Authoritative concepts: https://docs.typesafe.ai/concepts/use-case-map and https://docs.typesafe.ai/primitives/choice . Fetch current docs for contracts and limits. Choice selects among defined alternatives; Noul judges an independently useful proposition. Batch questions over shared state; they cannot see sibling answers. Vendor speed figures are not local end-to-end guarantees.

## Read-only replay recipe

1. Select the historical instruction or reconstruct a clearly labeled hypothetical variant. Preserve historical date/context explicitly; never interpret an old "yesterday" relative to the replay's clock.
2. Inspect the existing CLI, request taxonomy, actual candidate inventory, thresholds and decision client. Use the real configured API client, not fixture responses.
3. Invoke only read-only classification/resolution/lookup commands. Do not call prepare/confirm/import/write handlers or submit a historic authorization to an autonomous agent. Classification is not permission.
4. Record source text, candidate scope, returned probabilities/confidence, auxiliary judgments, chosen action, review gate, errors and elapsed time. Never record credentials. Store private artifacts with restrictive permissions.
5. Test both the model judgment and ordinary code's consumption of it. Keep recognition, identification, assignment, authorization and execution separate.
6. Report actual results and unresolved gaps. Do not silently repair production code during an explicitly read-only probe.

## Representative scenario matrix

- Import plus explicit analysis: import branch with analysis enabled, not two competing workflows.
- Import without analysis: import branch, no inferred request for prose.
- Explain an existing record, explicitly excluding import: analysis path; no write.
- Analyze and compare: both compatible needs must remain available; a split between valid analysis/comparison options is not automatically missing user context.
- Recommend equipment for a future activity: recommendation, never evidence of equipment worn historically.
- Correct equipment on an existing record, excluding reimport: correction/update intent needs an explicit category and guarded handler or escalation as unsupported. Do not reinterpret as recommendation or fabricate authorization.
- Exact known model/confirmed alias: deterministic identity lookup.
- Phonetic model name: Jev Choice over actual candidate identities, with unknown/no-match outcomes. A selected candidate does not prove historical usage.
- Wrong version or variant: no silent substitution. Evaluate model family as well as numbers; a shared version number on an unrelated product is not a compatible identity.
- Missing or multiple matching activities: explicit not-found/ambiguous result; no substitution from conversation cache.

## Branch-specific uncertainty

Observed failure shape: action Choice decisively selected analysis, while an independent "analysis requested?" Noul landed in the configured ambiguity band. The aggregate review gate unnecessarily blocked the action. A decisive recommendation likewise got blocked by uncertainty on an unused analysis question.

Fix the combination logic, not confidence by fiat:

- Derive logical implications from the selected category in code. Analysis/comparison categories already imply analysis.
- Consume optional analysis intent where it matters, such as import-with-analysis versus import-only.
- Ignore speculative judgments on unused branches, but never ignore applicable safety or authorization checks.
- Distinguish legitimate multi-intent overlap from ambiguity requiring a human.
- Test missing-category coverage before tuning thresholds. A classifier cannot select an omitted correction operation.
- Preserve raw distributions for diagnosis. Choice confidence is distribution concentration, not verified workflow correctness or permission.

Do not hard-code the replay's observed probabilities or elapsed times as enduring expectations. Add deterministic tests of branch consumption using valid mocked answers, then separately run live semantic evaluations on representative wording.

## Clean verification and data boundaries

- Use the affected project's standard non-watch test command after the final edit; inspect output as well as exit status. Exit zero with initialization exceptions or shutdown timeouts is not a clean run.
- For Node unit suites in a TanStack Start/Nitro app, separate `vitest.config.ts` from application `vite.config.ts` so testing does not boot app/server plugins. Minimal shape: `defineConfig({ test: { environment: 'node' } })` imported from `vitest/config`. Preserve needed aliases/setup; do not narrow test discovery to hide failures. Verify with the ordinary test command, TypeScript and diff checks, not only an empty-config workaround.
- Test fixtures must isolate environment loaders from real credential files, including shared-key fallback paths. Mock filesystem/home/env dependencies or supply controlled fixtures; never let a failing equality assertion print a production key.
- Mixed-language tools need their own verification. Do not rerun a committed one-off database mutation merely to satisfy a verification marker; use independent read-back and retained transaction evidence.
- For approved coaching repair, archive prior text, preserve genuine user notes and immutable measurements/assignments, use stale-row guards and a transaction, compare before/after invariants, and independently read back after commit. Separate generated coaching from user testimony. Garmin self-evaluation is not proof it was entered on a particular device, nor proof of shoe comfort or medical clearance.
- Report semantic replay, database persistence, code tests, installed skill synchronization, deployment and physical audio as distinct milestones.
