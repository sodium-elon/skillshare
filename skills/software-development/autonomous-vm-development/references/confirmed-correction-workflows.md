# Confirmed existing-record corrections under scoped vertical TDD

## Trigger

A user assigns a bounded correction workflow in a dirty, concurrently owned repository and forbids production mutations, routing changes, commits, configuration or deployment. This is distinct from importing/rebuilding a record.

## Scope and authorization contract

- Inspect ancestor and local project instructions plus initial Git status/diffs before editing; preserve other workers' changes even in assigned files.
- Pin operation kind, internal record ID, external ID, date, original association (nullable), target inventory ID, and real confirmation provenance in durable task state.
- Legacy persisted tasks must default to their original operation, never gain correction authority. Reject import approval at correction and correction approval at import before file reads, external APIs or repository access.
- Confirmation must echo the operation-specific facts. Represent a null original association explicitly rather than conflating it with omitted scope.
- Resolve identity from actual inventory; ambiguous/not-found selections require clarification. Selection is not evidence that the user approved the mutation.
- Claim only a confirmed task. Complete only after transaction verification; record failures without silently authorizing retries or a different target.

## Transaction contract

- Wire the real datastore adapter (for PostgreSQL, an actual `client.begin` callback), not merely an injected method with no production implementation.
- Re-read/lock the existing record and compare pinned identity and old association inside the transaction. Check inventory and ownership before writes; use deterministic association-lock order where appropriate and examine lock order relative to existing writers.
- Change only authorized fields. Preserve measurements, child records, and genuine user testimony; do not fetch/reimport external data to perform an association correction.
- Reconcile aggregates for both old and new associations, handling an originally unassigned record explicitly.
- Keep historical observations attached to their original identity. If schema changes are out of scope, append a clear historical provenance marker to permitted text fields; never relabel old observations as evidence for the new association.
- Persist a review flag for identity-dependent conclusions while retaining original analysis. Cover the missing-analysis-row case explicitly: a review-only row must be visibly unknown/unassessed, not invented coaching.
- Verify record identity/association and review state before commit. `rows.some(...)` alone is insufficient: an empty result passes vacuously. Require expected cardinality before inspecting row contents.
- An already-correct operation should perform no mutation, aggregate update or external fetch. Its reported review status must reflect any existing persistent review marker; matching the target identity does not repair or clear stale derived analysis.

## Disposable PostgreSQL integration

Mock SQL executors cannot establish that PostgreSQL can prepare and execute the generated statements. Exercise the actual driver and transaction boundaries using explicitly labelled fixtures, not fabricated API responses presented as live evidence.

- For a temporary-table harness, keep one database connection so session-local tables remain visible. Clone only table definitions into `pg_temp`, supply fixture rows, and redirect fixed internal schema qualifiers to the temporary namespace through a test-only executor. Never copy real user records or mutate the production tables.
- `LIKE ... INCLUDING ALL` does not reproduce foreign keys, and copied defaults may still reference shared sequences/functions. Supply fixture IDs explicitly and add constraints when claiming to test constraint behavior. Report exactly what the harness covers.
- Polymorphic functions such as `concat_ws` may require explicit parameter casts (`$2::text`, `$3::text`). A mocked executor will not catch PostgreSQL's inability to infer those parameter types; the real driver must validate the query.
- Snapshot fixture rows before deliberately failing readback. Assert rollback restores every affected table, including aggregates and audit/review text—not just the primary association.
- Verify successful correction, stale old-identity rejection, immutable measurements/user testimony/children, preserved historical observation identity, persistent review state and no-op preservation of that state.
- Close the connection in `finally` so session-local tables disappear even after a failing assertion. Promote a useful disposable probe into a repeatable repository verification script with an explicit package command; keep it separate from ordinary offline unit tests.

## Vertical test sequence

One behavior per completed RED→GREEN cycle, not a pile of independent red tests followed by a large implementation:

1. Durable scope survives reopening; mismatched operation/old association cannot confirm.
2. One end-to-end confirmed correction reaches the transaction and readback without external fetch or analysis.
3. Cross-operation approval is rejected before effects.
4. Missing dependent/review row is handled explicitly.
5. Empty or corrupt readback fails closed and rolls back.
6. CLI confirmation scope rejects missing/malformed operation-specific fields.

Existing guards that pass immediately are regression coverage, not newly demonstrated RED. Missing-export/unknown-command failures establish an API/scaffolding gap, not by themselves transaction correctness.

## Fixture and assertion pitfalls

- Distinguish SQL mutation targets from table mentions: `UPDATE shoes ... (SELECT ... FROM runs)` mentions runs but does not update runs. Assert the leading mutation target, not a broad substring.
- Type injectable SQL fixtures with a stable `Promise<Record<string, unknown>[]>` result rather than accidentally narrowing to the first mock's exact union of row shapes.
- Use validation consistent with existing identity formats. Do not silently replace an application's accepted UUID-format regex with stricter version/variant validation without a requirement and failing test.
- For Zod refined objects, verify extension compatibility; Zod 4 `safeExtend` supports extending an object that has refinements.
- Mocks prove contracts, SQL generation and simulated rollback; they do not prove live PostgreSQL execution. Report unit transport, adapter and disposable datastore integration as separate evidence levels.

## Verification budget and final handoff

Reserve execution budget for immediate GREEN after the last patch, then authorized regression/typecheck gates and final diff review. Do not start a new optional slice if it leaves no room to rerun it. Prefer small targeted patches and concise exploration over exhausting the turn on incremental reads.

If interrupted, report the last verified state precisely: newest edits after the last green are unverified. Include exact RED/GREEN commands, actual test counts, source/test paths and remaining gaps. Do not claim strict vertical TDD completion if multiple independent behaviors were batched or the final GREEN was never executed. Do not delegate unperformed verification to the parent while describing the task as complete.

A final CLI-validation patch made after passing transaction tests invalidates the earlier completion claim until the relevant command/validation tests and final authorized gates are rerun. Passing evidence is tied to the tested source state, not the task's overall narrative.
