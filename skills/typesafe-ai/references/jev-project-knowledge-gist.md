# TypeSafe Jev — Project Knowledge Resource (gist)

John's authoritative conceptual reference for working with Jev is a private
gist he pointed the agent to explicitly (`"you really must study JEV and how
to use it carefully"`):

  https://gist.github.com/pjburnhill/adf8d28efcad9df037bfdece178ef965

**To fetch it:** the full 32-char gist id is `adf8d28efcad9df037bfdece178ef965`
(the truncated forms 404). Use the GitHub API with that full id,
`https://api.github.com/gists/<full-id>`, and read the single file
"TypeSafe Jev — Project Knowledge Resource.md". The `gist.github.com/<user>/<id>`
→ `raw` guess 404s; go through the API. Write it to `/tmp/jev_<name>.md`.

## Core mental model from the gist (durable)

- **"Code calculates. Jev judges. Reasoning models reason/generate."** Code owns
  control flow, deterministic rules, and side effects. Jev supplies narrow
  bounded semantic judgements. Never let an LLM-style *generation* step sneak
  into a flow that should be a bounded Jev decision.
- "A five-second expert judgement at machine scale": if a knowledgeable expert
  could answer immediately without research/explanation/multi-step reasoning,
  it's Jev-shaped.
- **Three primitives:** Noul (probability a yes/no proposition is true — no
  separate confidence field), Choice (one option from a set ≤255, returns full
  distribution + confidence), Score (position on an ordered 2–10 level scale,
  may fall between levels).
- **Probability + confidence are first-class outputs.** "WHAT does Jev think?"
  and "HOW SURE is Jev?" are separate dimensions. Use the distribution, not
  just the winner.
- **Calibration ≠ correctness.** RLCD-calibrated probabilities do NOT guarantee
  an individual prediction right. `confidence` should inform automation,
  thresholds validated on real data, high-risk actions demand stronger
  evidence, uncertain cases escalate.
- **"Zero hallucinations" = schema/type-safe only** (can't emit an unexpected
  value outside criteria), NOT zero semantic judgement errors. A confident pick
  can still be the wrong one.
- **Independent questions run in parallel against the same state**; the answer
  to one does NOT become context for another. Fan out semantic questions,
  compose their answers in code. Serial Jev calls only for genuine information
  dependencies.
- **Suitability test:** Judgement + Bounded + Atomic + Context-contained +
  Fast-human + Machine-consumed. 5–6 yes = excellent; 3–4 = decompose; 0–2 =
  wrong tool.
- **Jev suitability heuristic from Claude docs is echoed here:** prefer Jev for
  quick bounded semantic judgement / classification / scoring / verification /
  ranking; use LLM/reasoning model for research, prose, code, novel strategy,
  deep multi-stage reasoning.

## Application lesson from the music-repair work

The "South of the Border by Ed Sheeran" fabrication happened because a
*catalog track-selection / research* path generation stepped in where the flow
should have been Jev choosing between confirmed artists. Fix: for bounded
selection (e.g. which intended artist is this garbled transcript name), run a
Jev Choice against DB-verified candidates; build the final command in code;
fail closed when no candidate clears the confidence gate.

### Pitfall: leak sibling state into a per-item Choice → wrong pick at low conf

When verifying EACH item of a multi-item request independently (e.g. both
artist slots of a `"X featuring Y"` collab), each Choice's **state must be
contained to that slot's own suspect term** — NOT the whole combined phrase.

Reproduction (real, live Jev): verifying the mangled primary "To The Loop" in
`"Play To The Loop featuring Stromae"` with state = the whole collab transcript
made Jev pick **Stromae (index 1) at conf 0.39** — because "Stromae" was already
correct in the transcript, Jev scored it over the mangled primary and the
primary failed the 0.6 gate (returned None → fell through to a fabricating
research path). Changing state to `{"transcript": <slot term only>}` made Jev
pick **Tove Lo (index 0) at conf 0.79**, comfortably over the floor.

Why it violates the gist: it treats two independent questions as if the answer
to one (featured = Stromae) could inform the other (primary). The gist is
explicit — *"the answer to question A does NOT become context for question B"*,
and *"ask narrow, context-contained questions."* Fan out per-item Choices, each
with only its own evidence; compose results in code.

Failing conf when state includes a sibling correct value is the telltale —
if a slot unexpectedly won't clear the floor, check whether another item's
name is contaminating that slot's `transcript`/state. Symptom profile: correct
candidate pool (Tove Lo present at index 0) but Jev keeps choosing the other
item (index 1) at low confidence.