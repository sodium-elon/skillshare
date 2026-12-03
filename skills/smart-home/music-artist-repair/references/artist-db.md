# Artist database detail (Postgres authority + DuckDB read replica)

Machine: Palladium (Ubuntu). Postgres is a John-owned binary at
`/home/john/.local/pgsql/usr/lib/postgresql/16/bin/postgres`, data dir
`/home/john/projects/postgres-hosting.workspace/data/postgres`, socket dir
`/home/john/projects/postgres-hosting.workspace/data/postgres-socket`.
DB is `palladium`; `alpharunner`, `iptvchannels`, `saveatrip` are schemas in it.

## Postgres schema

`music.artist_names`: 2,891,279 rows from the MusicBrainz per-entity artist
JSON dump (`artist.tar.xz` — NOT the 7.5 GB full dump; the per-entity
`json-dumps/<stamp>/artist.tar.xz` is ~1.6 GB). Each NDJSON record has
`name`, `sort-name`, `type` (Person/Group), `country`, `rating.value`,
`rating.votes-count`, `aliases[]`.

Columns: `name` (matchable string, may be an alias), `canonical_name`,
`fame` (MB rating votes), `popularity`, `source` ('musicbrainz' or
'musicbrainz-alias'), `mbid`, `artist_type`, `name_norm`
(`regexp_replace(lower(name),'[^a-z0-9]','','g')`), `name_dm` (dmetaphone).

Note: `fame` (= rating votes) is sparse (126k of 2.9M) but every famous artist
in practice has fame>0 — that's the notability filter for the partial index.

## Indexes that matter

```sql
set search_path = music, iptvchannels, public;
create extension if not exists pg_trgm;
create extension if not exists fuzzystrmatch with schema music; -- dmetaphone
-- The speed win: partial GiST over the notable subset (full-table KNN ~560ms).
create index artist_names_name_gist_notable_idx on music.artist_names
  using gist (lower(name) iptvchannels.gist_trgm_ops) where fame > 0;
create index artist_names_name_dm_idx on music.artist_names (name_dm);
create index artist_names_name_norm_idx on music.artist_names (name_norm);
create index artist_names_canonical_idx on music.artist_names (canonical_name);
```

`pg_trgm` and its opclasses (gist_trgm_ops / gin_trgm_ops) are installed in the
`iptvchannels` schema — always set `search_path = music, iptvchannels, public`
or reference them qualified.

## Build / load recipe

Extractor (`build_artist_index.py` — stream the NDJSON, emit
`name \t canonical \t fame \t source \t mbid \t type` lines; include canonical
name + Latin-script aliases; drop non-Latin junk).

**Backslash trap:** Postgres `\copy ... format text` treats `\` as an escape
char, so a name ending in `\` merges the next field. Backslash-double every row
before COPY:
`line.replace("\\", "\\\\")`.

Load: `\copy` into a temp stage, then `insert into music.artist_names
select distinct on (name) ... on conflict (name) do update`. Drop the GIN/GiST
indexes first for bulk speed, rebuild + `analyze` after.

## DuckDB read replica

Materialize once (`duckdb_materialize.py`): `CREATE TABLE artist_names AS
SELECT name, canonical_name, fame, popularity, name_norm, name_dm FROM
pg.music.artist_names` (via the `postgres` extension ATTACH), then
`CREATE INDEX artist_dm_idx ON artist_names (name_dm)`. ~131 MB, builds ~1 s.

Runtime lookup is read-only, one connection per process, guarded by a lock:
```python
SET temp_directory = '<abs>/tmp';        -- default '.tmp' is relative/evil
SET extension_directory = '<abs>/extensions';
SET home_directory = '<abs>';
SET memory_limit = '4GB';
SET threads = 14;                          -- 14-core box; threads=4 halves speed
SET preserve_insertion_order = false;
```

Candidate query merges two signals:
1. phonetic: `where name_dm = ? order by fame desc, popularity desc limit 6`
2. spelling: `where jaro_winkler_similarity(lower(name), ?) >= 0.72
   order by jaro_winkler_similarity(lower(name), ?) desc, fame desc limit 8`
   (full 2.9M scan ~35-40 ms warm at 14 threads — no index needed)

DuckDB has **no dmetaphone** — compute it in Python (`Metaphone` pkg,
`doublemetaphone(s)[0]`) and store `name_dm` in the replica. Its
`jaro_winkler_similarity` catches spelling garble that phonetics miss.

## Postgres fallback query

Used only when the DuckDB replica is absent/corrupt. Same scoring idea but the
phonetic code comes from Postgres `dmetaphone(%s)`, the KNN from the partial
GiST index, and Jaro-Winkler isn't available — so it's strictly weaker. Treat
DuckDB as primary, Postgres as safety net.

## Repro tests

- DuckDB candidate test: build a 3-row temp `artist_names` table with
  `("Tove Lo","Tove Lo",2,0,"tovelo","TFL")`, patch `ARTIST_DUCKDB_PATH` +
  `ARTIST_DUCKDB_THREADS=2`, assert `_duckdb_artist_candidates("Tuvalu")[0]`
  == "Tove Lo".
- Repair routing: `no_intent_match` must reach the music gate, and low-conf
  garbage must never pass the raw-passthrough floor.