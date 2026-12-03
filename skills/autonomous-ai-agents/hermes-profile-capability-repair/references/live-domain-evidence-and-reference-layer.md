# Live Domain Evidence + Researched Reference Layer

This reference captures the reusable architecture proven while repairing a specialized running-coach profile. The shoe rotation is the worked example; the method applies to any domain where stable external knowledge must be combined with changing personal evidence.

## Failure shape

The expert appears knowledgeable but produces stale or overconfident answers because:

- a static dossier omits newly added items;
- database metadata contains old prose such as “incoming” after actual use exists;
- manufacturer specifications are treated as personal proof;
- generic assignment records are mistaken for substantive observations;
- numeric fields hide source/sample-size uncertainty;
- replaying a stale seed overwrites current live metadata or accumulated totals;
- concurrent agents change the same rows/files and leave values, provenance notes, and timestamps disagreeing;
- verification checks files but not the target profile's resulting behavior.

## Four-layer architecture

### 1. Live personal evidence

Use a database or durable structured files for:

- active/inactive ownership state;
- usage count, dates, and authoritative totals;
- observations, symptoms, preferences, and outcomes;
- comparable-event metrics;
- safety-critical history.

Query this layer for every answer where recency matters. Never cache derived “best for me” conclusions in persona text.

### 2. Researched hypothesis reference

Use `references/` for:

- manufacturer construction and nominal specifications;
- independent measurements;
- intended role/use;
- plausible mechanisms and risks;
- source links and uncertainty.

Label nominal versus measured values, identify sample size for weight, and mark retailer convergence separately from manufacturer confirmation.

### 3. Method in SKILL.md

The umbrella skill should define:

- authority order;
- trigger conditions;
- exact query workflow;
- evidence tiers;
- matched-comparison discipline;
- zero-use onboarding;
- drift detection;
- completion criteria.

Keep bulky SQL and the detailed dossier in references, with one-line pointers from SKILL.md.

### 4. Replay seed / disaster-recovery snapshot

A seed is not another live authority. Its default contract should be:

- insert missing domain entities;
- preserve existing live entities and their accumulated specs, totals, status, notes, and observations;
- expose destructive restore or forced-update behavior only through an explicit separate mode;
- synchronize accepted live metadata corrections back to the snapshot for clean recovery.

A “re-runnable” importer that unconditionally upserts evolving live rows is a rollback mechanism wearing a friendly name. Protect the contract with a regression that proves existing rows survive replay while missing rows still bootstrap.

## Evidence ladder

A useful default ladder:

- **0 observations:** theoretical; external context only.
- **1–2 observations:** anecdotal; report events and symptoms, do not rank.
- **3–4 comparable observations:** emerging pattern.
- **5+ comparable observations:** directional personal evidence.
- **Repeated matched comparisons:** strongest available personal evidence.

The sample count must be paired with comparability. Five events across different missions and conditions do not become causal proof by arithmetic.

## Reconciliation sequence

1. Inventory every active item from the live source.
2. Compare inventory against reference headings and the replay seed; identify missing and stale entries.
3. Query linked history and authoritative totals.
4. Query substantive observations separately from generic linkage/audit rows.
5. If concurrent edits are suspected, correlate row values, provenance notes, `updated_at`, file mtimes, active processes, and sessions before writing. A value change without a matching timestamp update is an integrity smell; do not infer actor or chronology from one timestamp.
6. Research current external specifications and construction.
7. Choose canonical numeric values using the source hierarchy:
   - pair-specific/direct evidence when the system explicitly tracks the user's item;
   - manufacturer nominal;
   - reliable independent measurement;
   - converging secondary sources;
   - otherwise null.
8. Preserve provenance, sample-size caveats, regional/listing disagreement, and uncertainty in metadata notes.
9. Preserve personal and safety-critical observations in the observation layer.
10. Remove cached historical claims contradicted by live rows.
11. Apply database changes transactionally and verify every expected row.
12. Synchronize accepted metadata to the seed snapshot, while preserving live rows by default during future seed replay.
13. Compare complete inventories and exact canonical fields; do not stop after fixing only the discrepancies named in the report.
14. Add a regression proving seed replay skips existing rows and inserts missing rows.
15. Update the reference and class-level method.
16. Run exact seed↔DB parity, parse checks, focused/full tests, typecheck/build as applicable, and a fresh target-profile probe.

## Zero-use onboarding pattern

For a newly added item with no personal history:

1. Confirm active status and zero linked observations.
2. State “no personal evidence yet.”
3. Use external construction only to choose a conservative first mission.
4. Define what must be recorded afterward.
5. Include delayed effects when relevant—not merely during-event impressions.
6. Refuse durable ranking after one observation.

For footwear, the first-run observation set included comfort, stability, fit/hotspots, perceived cushioning/response, mechanics, during-run symptoms, and next-day calf/Achilles/foot response.

## Fresh-profile verification probe

A successful repair is not proven by file presence. Start a fresh target-profile session and ask it to:

- load the governing skill and both references;
- query the live source;
- report exact linked count and authoritative total;
- state the evidence tier;
- distinguish external construction from personal history;
- identify absent observations;
- refuse unsupported ranking;
- prescribe the next observation protocol.

Treat an answer based only on the dossier as a failed verification even if its specifications are correct.

## Pitfalls

- Do not duplicate raw personal history into the dossier.
- Do not erase safety observations while cleaning stale metadata.
- Do not convert conflicting specifications into false precision.
- Do not infer that a source is authoritative merely because several retailers copied it.
- Do not restart an unrelated or unauthorized gateway merely to test a skill; a fresh profile-scoped CLI session is sufficient for behavioral verification in many cases.
