# TypeSafe System One — TypeScript client integration pattern

Verified working pattern for calling `POST https://api.typesafe.ai/v1/systemone`
from a TanStack/Nitro/Next.js TS codebase. Mirrors the API reference at
`https://docs.typesafe.ai/api.md` (read it first; shapes below were current at
time of writing, jev-latest -> jev-1.13.0).

## Shape of a request

Send ONE request per state, with independent questions asked together (they run
in parallel and cannot see each other's answers). Each question is one of
`noul` / `choice` / `score`:

- `noul`   -> yes/no, answer is a probability 0..1 (NO separate confidence field)
- `choice` -> picks one of a criteria map, returns that + full distribution + confidence
- `score`  -> rates along ordered criteria levels, returns weighted value (can land
              between levels) + legend + probabilities + confidence

Key asymmetry to respect: a `noul` answer IS its own probability (no confidence);
`choice`/`score` carry a derived `confidence` from distribution concentration.
Do not invent a confidence field for noul.

Auth: `Authorization: Bearer <key>`. Key from `process.env.TYPESAFE_API_KEY`,
set in the app's env file (project `.env` / env-profile, NOT hardcoded, NOT in
memory). Keep server-side.

## TS types (the important part)

Model each answer with a REAL discriminated shape per question key, not a generic
union. A single `type RawAnswer = choice|noul|score` union breaks the moment you
access `.choice`/`.noul`/`.score` — `tsc` (not vitest, which only transpiles)
will flag `Property does not exist`. Type the response map field-by-field:

```ts
interface RawChoiceAnswer { type: 'choice'; choice: string; probabilities: Record<string, number>; confidence: number }
interface RawNoulAnswer   { type: 'noul';   noul: number }
interface RawScoreAnswer  { type: 'score';  score: number; legend: Record<string, string>; probabilities: Record<string, number>; confidence: number }
interface RawResponse {
  model: string
  answers: { runType: RawChoiceAnswer; injuryRisk: RawNoulAnswer; enjoyment: RawScoreAnswer }
  usage?: { input_tokens: number; output_tokens: number }
}
```

Always run `tsc --noEmit` in addition to the test suite. Vitest only transpiles
via its runner and will NOT catch type errors the union causes.

## Structure: keep HTTP out of the parser

Split into three pieces so unit tests never touch the network:

1. `buildRequest(note)` — pure, returns the JSON-serializable top-level body.
2. `parseResponse(raw)` — pure, validates + maps raw answers to typed domain
   result, applies thresholds (e.g. flag injury when noul >= 0.6). Throw on
   out-of-range / unknown-choice values.
3. `analyze(note, { apiKey?, fetchImpl? })` — thin: resolve key (opts ?? env),
   POST, throw with status on `!res.ok`, parse. `fetchImpl` defaults to global
   `fetch` but is injectable for tests.

Include a no-match/`unknown` option in Choice criteria so the model can decline
to guess when evidence is thin — a selection API can only pick from candidates
you enumerate, so coverage of the criteria map is your responsibility.

## Vitest mocking — real gotcha

Use REAL `Response` objects, not hand-rolled `{ ok, status, json }` shapes, and
type the mock as `typeof fetch`:

```ts
const ok = vi.fn<typeof fetch>(async () => new Response(JSON.stringify(resp), { status: 200 }))
```

Two traps that both break:

- Passing a hand-rolled shape to `fetchImpl` fails `tsc` (doesn't satisfy `Response`).
- Reusing one shared mock across tests: call history accumulates, so asserting on
  `mock.calls[0]` asserts on a STALE earlier call. Call `ok.mockClear()` before
  the test that reads `calls[0]`, or assert on the last call.

## Verification loop

- RED -> GREEN per TDD: builder, parser, wrapper one vertical slice at a time.
- Live round-trip after unit tests: a throwaway harness that loads the env file
  via `dotenv`/`config`, calls `analyze`, prints results + latency, then delete
  the harness (keep only the module + tests). Sanity-check that an ambiguous
  input can yield `unknown` and that a pain note flags high injury risk.