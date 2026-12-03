# Saveatrip product & architecture reference

Distilled from the repo-owned `memory.md`. When these details drift from the
repo, the repo file wins.

## Product intent

Save a Trip is a service for saving flight-trip details after a user finds a
good price online. It is **not a booking engine** — it is a place to research,
compose, compare, and later revisit trip options.

Requirements:

- Multiple users; a user can have many trips.
- A trip = a travel idea between a start and an end destination.
- Within a trip, the user can save multiple itinerary candidates.
- A candidate is one possible trip option composed from one or more priced
  slices (differing by dates/times, airlines, flight numbers, slice/segment
  counts, and departure/connection/arrival airports).
- Fundamental principle: users compose candidates from researched slices. The
  price-bearing unit is usually the slice, not the whole itinerary. A slice can
  contain one or more flight segments.
- Itinerary totals are primarily comparison values derived from slice prices;
  whole-itinerary/package prices may exist but are not the normal source of truth.
- An IATA flight number is not free text: it represents a limited set of
  scheduled possibilities (operating days, possible airports, airline context,
  seasonal/schedule-window changes).

## Schema model

`users` → `trips` → `itinerary_candidates` → `itinerary_slices` (price-bearing)
→ `flight_segments` → `flight_segment_codeshares`; plus `airlines`,
`flight_services` (airline + service-number identity), `countries` (ISO
3166-1 alpha-2 + inline SVG flags), `cities`, `airports` (IATA codes).

- Flight-number rule: don't duplicate the airline code inside normalized
  flight-service identity. A segment may keep `observed_flight_number` (e.g.
  `SK945`) for import/display fidelity, but `flight_services` models the
  reusable service as `airline_id + service_number` (SK airline id + 945).
- Codeshare rule: the flight number shown to the user is primary; equivalent
  codeshares display in brackets, e.g. `AF1263 (SK1244, LH4302)`. Model as one
  `displayed_flight_service_id` on `flight_segments` plus optional rows in
  `flight_segment_codeshares`.
- Known gap: flight numbers need a richer model once the app validates/reuses
  flight data — a segment is a concrete occurrence at a date/time, while a
  service number belongs to a scheduled service pattern with constrained
  route/day possibilities.

## Edit behavior

Trip editing loads DB rows into the same nested form values used at creation;
saving deletes the trip's existing candidates and reinserts candidates, slices,
segments, and codeshares in one transaction (trip ID preserved, child IDs not).
Acceptable while nested rows are form-owned. If future workflows attach
comments/audit/external imports/price observations to specific rows, carry child
IDs through the form schema and update rows individually.

## Architecture & boundaries

- `src/routes`: TanStack Router file routes. `src/server`: same-origin server
  functions. `src/db`: Drizzle schema, server-only client, validators.
  `src/env`: typed env access (server-only modules use `.server.ts`).
- `src/features/*/components/*.container.tsx`: app adapters (schemas, defaults,
  aggregate paths, business rules) — no server calls or navigation.
- `src/features/*/components/*.data.tsx`: route/use-case orchestrators
  (fetching, DTO mapping, forms, server calls, navigation, state).
- Server-only files use `.server.ts` when they touch DB clients, secrets, or
  server-only env vars.
- App-agnostic components must not import from `src/db`, `src/server`,
  `src/env/*.server`, or `src/routes`.
- Storybook: `Components/*`, `Containers/*`, `Data/*` categories; container/data
  stories use the shared memory-router/MSW harness. `src/mocks` holds MSW
  handlers, mock data, worker setup, server interceptor setup, and base URL
  helpers. Mock mode: `pnpm dev:msw` or `MSW=true VITE_MSW=true`.
- Reusable form views live in `src/components`; trip-specific TanStack Form
  adapters in `src/features/trips/components/*.container.tsx`. Editable field
  variants (`FieldTextEditable`, `FieldSelectEditable`) support read/edit modes;
  prefer generic editable controls over domain-named wrappers.
- Browser automation and AI provider SDKs used by `/extract` are server-only
  concerns; keep Playwright and provider adapters out of presentational
  components and client utility modules.

## Visual asset rules

- Airport country flags: `flag-icons` classes (`fi fi-se`) for trip-level route
  badges only — never inside slice segment rows (keep those compact codes).
- Airline visuals: `soaring-symbols` assets via Vite `import.meta.glob` against
  the package JSON + SVGs; **never import the package's main API** (Node-only
  modules at top level). Prefer `icon.svg`, fall back to `logo.svg`; show the
  symbol next to flight numbers, not the wordmark.

## Local environment

- App port 3010 (env values loaded from the repo's local env profile), Storybook
  6010, seed user `demo@saveatrip.test`. Local seed: trips `ARN-MIA-ARN` and `ARN-CDG-ARN`, each
  with three candidates of priced slices (example data, not authoritative).
- `/extract` is a local import/extraction workbench supporting Anthropic,
  OpenAI, Gemini (via `@tanstack/ai-gemini`, `gemini-2.5-flash`,
  `GEMINI_API_KEY` or `GOOGLE_API_KEY`).

## Open backend questions — do not resolve unilaterally

- First authentication/user-identity strategy.
- Trip directionality (directional, round-trip, one-way, flexible).
- Preferred name for composed options (`itinerary_candidates` vs alternatives).
- Itinerary totals: stored snapshots, computed, or both.
- Whether schedule/route-day validation tables are needed now.
- When nested child IDs become stable user-visible entities.
