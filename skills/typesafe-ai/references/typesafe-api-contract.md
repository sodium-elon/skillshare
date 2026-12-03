# TypeSafe Jev API — verified contract snapshot

Verified live 2026-09-20 (default profile, Palladium VM). Upstream live docs remain the source of truth; this file records what actually worked, including the OpenRouter alternate route.

## Primary: TypeSafe direct API

- Endpoint: `POST https://api.typesafe.ai/v1/systemone`
- Auth: `Authorization: Bearer <TYPESAFE_API_KEY>`
- Body: `{ state, model: "jev-latest", questions: { <id>: { type, instructions, criteria } } }` — all three primitive types in ONE request run in parallel
- Answer shapes: noul → `{type:"noul", noul: 0..1}` (no confidence field); choice → `{type, choice, probabilities, confidence}`; score → `{type, score (float, lands between levels), legend, probabilities, confidence}`
- Response envelope: `{ model, answers: {...same question ids...}, usage: {input_tokens, output_tokens} }`
- `jev-latest` alias resolved to `jev-1.13.0` on 2026-09-20
- Latency ~0.4–0.7 s for a 3-question request. Errors: 401 bad key, 422 validation, 429 rate limit, 529 overloaded
- Key storage on Palladium: `~/.hermes/secrets/typesafe.env` (chmod 600) and project `env-profiles/*.env` (outside any git repo)

## Fallback: OpenRouter Decisions API (alpha)

- Endpoint: `POST https://openrouter.ai/api/alpha/decisions`
- Model id: `"typesafe/jev-1.13"` (pinned version; no `-latest` alias there)
- Same `state`/`questions` body; answers shape is IDENTICAL. Extra top-level fields appear (`id`, `provider: "TypeSafe"`, `usage.cost`) — parsers that only read `.answers` work unchanged
- Auth: `Bearer <OPENROUTER_API_KEY>`; optional `HTTP-Referer`/`X-OpenRouter-Title` headers (rankings only, skippable)
- Verified live: same verdicts, ~0.42 s, cost metered per call (`1.7934e-05` for the classic 3-question ticket)
- Caveat: **alpha endpoint** — keep the direct API primary, OpenRouter as a one-retry fallback only. Minimal design (John's explicit preference): try primary → catch → if an OpenRouter key is available retry once with `{...body, model: OPENROUTER_JEV_MODEL}`, else rethrow the primary error. No flags, no retry loops.

## Worked integration pattern (AlphaRunner run-note intelligence)

Committed in the alpharunner repo (`src/lib/note-intelligence.ts`, `scripts/analyze-note.ts`, commit 262c0f9 + 6a585ac + b43798a):

- `buildNoteIntelligenceRequest(note)`: one parallel request, three primitives — runType Choice (criteria include an `"unknown"` escape hatch), injuryRisk Noul, enjoyment Score `["Negative","Neutral","Positive"]`
- `parseNoteIntelligence`: validates and flags injury at a threshold constant (0.6)
- `analyzeRunNote(note, {apiKey?, openRouterApiKey?, fetchImpl?})`: injectable fetch keeps live HTTP out of unit tests; key defaults from env
- CLI for agents/coach profiles: `pnpm dotenv -e ../env-profiles/local.env -- tsx scripts/analyze-note.ts "<note>"` → JSON judgments
- Policy encoded in the consumer skill: **"no note, no judgment"** — never fabricate note text to force an analysis; model output is evidence for coaching records, not truth; telemetry and the medical boundary outrank it
- TDD notes: hand-rolled mock objects fail `tsc` against `typeof fetch` — use real `new Response(JSON.stringify(x), {status: 200})`; `vi.fn<typeof fetch>()` needs `.mockClear()` when a mock is reused across tests (stale call indices otherwise)
- Live-verification recipe: temporarily pass an invalid `apiKey` → TypeSafe 401 → fallback fires → real Jev verdict proves the whole chain with one script
