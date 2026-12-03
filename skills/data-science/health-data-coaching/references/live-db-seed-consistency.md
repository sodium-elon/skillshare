# Live Database and Seed-Snapshot Consistency

Use this pattern when a health/training application has both a live database and a JSON/CSV seed or restore snapshot.

## Authority model

- **Before first import:** the seed is bootstrap authority.
- **After a row exists:** the live database is authoritative for mutable facts such as mileage, status, observations, notes, and accepted specification corrections.
- **Disaster recovery:** synchronize accepted live metadata back into the seed snapshot, but do not let routine seed reruns overwrite existing live rows.

A seed is not a second live database. Treating both as writable authorities creates oscillation, stale mileage, and competing-agent edits.

## Safe importer policy

For domain rows that evolve after creation (shoes, devices, athletes, plans):

1. Resolve the deterministic key/UUID.
2. Query for an existing live row.
3. If missing, insert from the seed.
4. If present, preserve it by default.
5. Require a separate explicit restore/update path for destructive seed-to-live replacement.
6. Report inserted and skipped-existing counts.

Do not silently convert null seed fields into null live fields on rerun. A stale null must not erase later researched data.

## Specification reconciliation

When sources disagree:

1. Record a pair/device-specific canonical value when direct evidence exists.
2. Preserve credible alternative published values in provenance notes.
3. Prefer defensible non-null values over nulls, but keep null when evidence is genuinely unreliable.
4. Keep sample-size qualifiers for weight and measured-versus-nominal qualifiers for stack/drop.
5. Never leave a canonical field contradicting its own provenance note.

## Concurrent-edit investigation

- Capture live values, `updated_at`, seed values, and file mtimes before editing.
- Compare the working audit against other active sessions/processes when available.
- Do not infer authorship from a timestamp alone; state when the exact actor is not traceable.
- Reconcile once into a declared authority model instead of repeatedly reverting individual fields.

## Regression pattern

Add a policy-level test before changing the importer:

```ts
expect(shouldInsertSeedRecord([{ id: 'existing' }])).toBe(false)
expect(shouldInsertSeedRecord([])).toBe(true)
```

Then wire the importer to skip existing mutable domain rows. Verify:

- focused regression passes;
- complete test suite and typecheck pass;
- build passes;
- seed parses;
- seed/live parity is exact for the intended canonical fields;
- scratch verification artifacts are removed;
- diff is clean.

Do not run a broadly destructive historical import against the live health database merely to test one preservation branch. Use a policy test or isolated temporary database.

## AlphaRunner field set used in the originating case

Shoe parity compared:

- `role`
- `category`
- `stack_height_mm`
- `weight_g`
- `drop_mm`
- `total_km`
- `status`
- `purchased_date`
- `notes`

The importer preserved existing shoe rows while retaining legacy upsert behavior for users/runs and replacement behavior for seeded run children. Keep that boundary explicit; protecting shoes does not make the entire import command non-destructive.
