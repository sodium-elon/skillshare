# Large Music Artist Index for Voice Repair

Use this when STT garbles artist names and the resolver needs a fast, bounded candidate list drawn from real entities rather than model generation.

## Architecture

Keep two intentional copies with distinct roles:

1. **PostgreSQL authority** — lives beside application schemas in the existing database (for example `palladium.music.artist_names`). It is refreshable, inspectable, and the fallback when the read replica is absent.
2. **Native DuckDB read replica** — a compact materialized file used by the voice process. Do not query PostgreSQL through DuckDB `ATTACH` on every utterance; `ATTACH` is useful for refresh, but a native file avoids socket/network conversion and gives fast vectorized string scans.

The source-of-truth dataset is the MusicBrainz per-entity artist JSON dump (`artist.tar.xz`), not an ad-hoc list. Extract canonical names, English/Latin-script aliases, MBIDs, artist type, and rating vote count as a modest fame signal. ListenBrainz sitewide statistics may enrich popularity, but its API currently caps the sitewide artist response at 1,000; do not mistake that for a complete bulk feed.

## PostgreSQL schema and indexes

Recommended fields:

```sql
create schema if not exists music;
create table if not exists music.artist_names (
  name text primary key,
  canonical_name text not null,
  mbid text,
  artist_type text,
  fame integer default 0,
  popularity integer default 0,
  source text not null,
  name_norm text,
  name_dm text,
  updated_at timestamptz not null default now()
);
```

Use `pg_trgm` and `fuzzystrmatch`:

- trigram GIN/GiST on `lower(name)`
- btree on `name_dm`
- btree on `name_norm`
- optional **partial GiST** on `lower(name) WHERE fame > 0` for notable-artist KNN

On this system the extensions were installed in another schema; qualify operator classes or put that schema on `search_path` rather than assuming `public.gin_trgm_ops`.

## Import pitfalls

### PostgreSQL COPY backslash semantics

`COPY ... FORMAT text` treats backslash as an escape. A legitimate artist such as `/Speed\Kill/Hate\` can escape the following tab and shift fields. Before `\copy`, double every backslash in the TSV, or use a format/escaping strategy that preserves literal backslashes. Validate field counts and run `ON_ERROR_STOP=1`.

### Source-priority and fixed caps

Candidate lists are capped, so order and quotas are load-bearing. A 15-name static vocabulary can fill a 12-candidate cap and silently evict the database. Prefer:

1. term-targeted database candidates;
2. static vocabulary only when the database returns nothing;
3. live catalog search as the noisiest fallback.

Unit tests must stub both database providers by default; otherwise results depend on the host's live 2.9M-row index.

## Native DuckDB configuration

Install `duckdb` in the gateway's actual venv. Per DuckDB's configuration model, set options explicitly on the connection and verify them with `current_setting()` / `duckdb_settings()`:

```python
con = duckdb.connect(DB_PATH, read_only=True)
con.execute("SET temp_directory = ?", [ABS_TEMP_DIR])
con.execute("SET extension_directory = ?", [ABS_EXTENSION_DIR])
con.execute("SET home_directory = ?", [ABS_WORK_DIR])
con.execute("SET memory_limit = '4GB'")
con.execute("SET threads = 14")
con.execute("SET preserve_insertion_order = false")
```

Why explicit paths matter: DuckDB defaults `temp_directory` to relative `.tmp`, so spills follow the caller's CWD. Pin all paths to the index directory.

Use `INSTALL postgres; LOAD postgres; ATTACH '<dsn>' AS pg (TYPE postgres, READ_ONLY)` to build/refresh the native file, then materialize:

```sql
create table artist_names as
select name, canonical_name, fame, popularity, name_norm, name_dm
from pg.music.artist_names;
create index artist_dm_idx on artist_names(name_dm);
```

For runtime, use a lazy persistent read-only connection protected by a process lock. Re-opening/configuring per utterance adds avoidable cold overhead. Track the connected path so tests can replace the DB and force reconnection.

## Candidate lookup

DuckDB has vectorized `jaro_winkler_similarity`, `levenshtein`, and `damerau_levenshtein`, but no built-in `dmetaphone` in 1.5.5. Precompute `name_dm` during materialization and compute the query code with Python's `Metaphone` package (`doublemetaphone`). Verify compatibility on representative names.

Combine:

- **phonetic ART-index probe**, fame ordered and tightly capped;
- **Jaro-Winkler scan**, fame/popularity tie-breaks.

Phonetic candidates should lead, because an exact spelling candidate may itself be the obscure wrong artist (`Tuvalu`) while the spoken intent is the famous phonetic match (`Tove Lo`). Jaro-Winkler fills spelling misses (`radiohed`→Radiohead, `beetles`→The Beatles, `daft pnk`→Daft Punk, `beyonce`→Beyoncé).

Measured reference on ~2.9M names:

- DuckDB native file: ~131 MB
- warm vectorized lookup: ~38–41 ms at 14 threads
- first cold lookup: ~80–90 ms
- PostgreSQL indexed fallback: ~30 ms

Keep the fallback: DuckDB is the optimized read replica, not the authority.

## Safety boundary

The index proposes real candidates; it does not authorize playback. A low-confidence Jev choice must still clarify. Do not lower the chooser floor just to make a stubborn phrase pass: a marginal primary-artist repair can feed a downstream song/collaboration resolver and produce a confident but wrong command.

Repair every entity slot independently. Fixing `Tuvalu`→`Tove Lo` while leaving `Strahan` unrepaired does not make the full request safe.

## Verification

Before deploying:

1. Compare PostgreSQL and DuckDB row counts.
2. Probe representative garbles and exact names.
3. Verify effective DuckDB settings with `current_setting()`.
4. Run the full test suite.
5. Copy workspace plugin files to the installed plugin and verify byte-identical hashes.
6. Restart only with authorization; confirm gateway health, active STT model, and dry-run mode.
7. Perform a physical Hey Jarvis dry-run and inspect the event log after a fresh baseline.

## Cleanup after seeding

After row-count, key-record, checksum, and runtime-query verification, remove disposable duplicates:

- extracted MusicBrainz NDJSON;
- downloaded archive (if re-download is acceptable);
- raw and COPY-escaped TSVs;
- one-off build/benchmark scripts;
- DuckDB spill files.

Retain only the intentional Postgres authority, native DuckDB read replica, and configured DuckDB extension/cache directories. Measure disk before and after cleanup.
