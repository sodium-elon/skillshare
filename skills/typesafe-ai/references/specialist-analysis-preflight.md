# Jev preflight for specialist analysis

## Pattern

Use Jev to reduce a specialist's preparation/search burden before expensive
reasoning begins. This complements routing and final-claim verification; it is
not another free-text analyst or a replacement for the specialist.

1. **Normalize once in code.** Project recurrent provider schemas into a small,
   versioned evidence record. Calculate metrics and consistency checks, preserve
   units/source labels, validate identities, and represent missing values
   explicitly. Same provider/device does not prove unchanged schema, calibration,
   conditions or measurement provenance.
2. **Build bounded context concurrently.** Retrieve current mutable assignments,
   dated readiness/recovery observations, relevant plan/user testimony and a
   bounded historical window. Compute aggregates and shortlist real candidate
   records in code. Historical comparators must predate the target; never leak
   future results into retrospective analysis.
3. **Batch independent semantic questions.** A Choice can prioritize an
   investigative lens; Nouls can assess specific evidence-review needs and
   relevance of shortlisted reference passages; a Choice/Score can select/rank
   comparator sources. Include useful existing questions in that same request
   rather than serially classifying the same evidence again. Do not ask Jev to
   redo known repetition counts, arithmetic or exact-ID lookups.
4. **Compose guarded decisions in code.** Preserve mandatory evidence/safety
   checks independently of relevance ranking. Consume speculative answers only
   when their premise applies. A useful reference can remain optional without
   blocking unrelated analysis. Source selection is a retrieval suggestion, not
   proof of causality or observed improvement.
5. **Return an analysis brief, not generated coaching.** Include normalized
   observations, derived metrics with methods, actual source/run IDs, relevant
   source paths, ranked investigation tasks and unresolved limitations. Every
   evidence pointer must resolve inside the delivered brief or its linked source.
   The owning specialist retrieves selected detail and performs the reasoning.
6. **Cache raw judgments, render current policy.** Hash canonical normalized
   evidence, original user testimony/request, current assignments, calibration
   and source freshness, reference versions/hashes, model identity and complete
   question meanings. Use a bounded freshness policy. Refresh mutable evidence
   before cache lookup. Re-render the brief with current composition policy;
   do not reuse stale rendered conclusions just because raw judgments are cached.

## Composition pitfalls exposed by the Sportscoach experiment

### A plausible priority is not evidence that a condition was observed

A historical recovery run had low wakeup readiness/non-restorative sleep and
very low reported exertion. Jev correctly prioritized recovery-context review.
When readiness and sleep were removed in a controlled derivative, the main
Choice still proposed recovery, while a separate Noul did not support a
supplied recovery concern.

Independent questions do not see one another's answers. Do not presume agreement.
If the output asserts an **observed** adverse condition, require applicable source
presence/provenance and the relevant judgment before presenting it as a finding.
Retain disagreements in the audit record and downgrade unsupported findings to
an unresolved investigation hypothesis. It can still be legitimate to retrieve
missing context; distinguish that from claiming the missing context was adverse.
Do not turn missing recovery data into either good recovery or poor recovery.

### A split comparator choice can mean multiple useful sources

For one base run, comparator probabilities were 0.56 and 0.32, with Choice
confidence 0.41. Both were real, same-shoe prior sessions. For low-risk retrieval,
a bounded top-two beam is preferable to pretending the winner is uniquely correct
or blocking the entire analysis. Validate beam/threshold policy for the domain;
these numbers are an example, not permanent defaults. Retrieve candidates in
parallel and validate detailed comparability/power provenance before drawing
conclusions. Do not transfer this leniency to identity confirmation or writes.

### Keep mandatory evidence outside optional reference ranking

Core measurement provenance, applicable safety evidence, original symptoms and
actual worn-shoe knowledge must not disappear because an optional-source Noul is
low. Conversely, a possible future use for a threshold/sprint/causal-comparison
reference does not justify loading it into every first-pass analysis.

### Separate related-but-distinct observations

- Wakeup readiness and post-exercise readiness are different contexts. Match date
  and observation type; do not claim temporal precedence without exercise timing.
- User-entered RPE is exertion testimony, not shoe comfort or absence of symptoms.
- Garmin compliance/benefit labels are attributed watch judgments, not independent
  proof of exact prescribed targets or physiological calibration.
- Garmin and Stryd watts are separate channels. Stored historical provenance is
  not the same as fresh raw validation. No cross-source economy comparison.
- Missing CP/zone calibration prevents exact zone claims, not all descriptive
  execution analysis. Preserve useful analysis and scope the unresolved gap.

## Evaluation recipe

Use genuine source evidence, with expected answers held exclusively in the
external evaluator. Label synthetic summaries and masked/modified derivatives
clearly; never attribute them to the user or pretend they were historical notes.

Test at least:
- Representative different session/workflow types and relevant source selection.
- Missing optional context versus missing required measurements.
- Source/units/provenance changes and conflicting labels/testimony.
- A selected source's actual existence, identity and chronological eligibility.
- Independent-question disagreements and multiple acceptable retrieval candidates.
- Exact-input caching plus invalidation on changed evidence, assignments,
  calibration, original notes/request, references and question semantics.

Keep metrics separate:
- Cold API request wall time versus cache-hit time and full specialist latency.
- Normalized evidence bytes versus full request bytes and actual billed tokens.
- Model-only judgment correctness versus deterministic safeguards/harness checks.
- Useful source selection versus missed important evidence and specialist-rated
  final analysis quality.

A small passing harness is not a clinical accuracy rate. Byte reduction is not
proven token savings or an end-to-end speedup. Preserve failed cases rather than
only reporting the post-guard success count. Validate held-out examples and the
complete workflow before claiming faster, more accurate specialist analysis.

## Bounded historical demonstration (2026-10)

Two real Garmin/Stryd session snapshots were tested with six questions in one
TypeSafe direct request. Cold calls took approximately 0.25–0.27 seconds;
normalized measurement/context JSON was approximately 4 KB versus 161–172 KB of
compact source JSON. Full requests were approximately 14 KB and roughly 5,360
input tokens each. Three explicitly modified missing-evidence controls exposed
the priority/evidence disagreement above. These are experimental observations,
not latency guarantees or representative accuracy evidence. The standalone
prototype was not production integration.

## Integration lessons: prove the caller path, not just the helper

### Container presence is not usable evidence

Date/observation-type matching alone admitted wakeup records with absent,
non-finite or out-of-range scores, and sleep records with blank feedback and
invalid duration. Those containers could enable a recovery finding even when
no usable observation was supplied. Parameterized RED tests exposed the cases;
contract-aware normalization made invalid observations remain missing.

Validate measurements against the provider contract before model input. Require
finite usable numbers or meaningful nonblank source text, not just an object,
heading or matching date. Keep invalid fields explicitly missing even when
another field makes the observation usable. Do not invent clinical thresholds
from this example or conflate lack of recording with an observed adverse result.

### Request assembly and response projection are separate seams

Pure helper tests did not replace a real caller probe. The canonical caller
initially omitted the reference catalog before building reference questions;
separately, computed mandatory/optional source lists were not emitted in the
returned brief. Verify both seams:

- Required question dependencies are present in the assembled batch state.
- Existing workout questions and new independent questions share one request.
- The emitted brief actually includes source floors, ranked branches and gaps.
- Raw original judgments and unknowns survive composition.
- Optional repository failures do not erase valid descriptive execution evidence.
- A real read-only handler invocation resolves the intended target and leaves
  the stored identity/assignment unchanged afterward.

### Compact model input does not imply compact specialist input

An API request can be compact while the command still emits bulky raw provider
series alongside the brief. Measure what the actual specialist receives. A
JSON-only output projection can put the brief first, retain features/judgments,
source links and required calendar context, and omit raw sleep/readiness series
without introducing a second analyzer or breaking the detailed-output interface.
Preserve command failures through the pipe (for example, shell `pipefail` and
`jq -e`); do not repeat inference solely to change output formatting. Test the
projection on a real result and ensure material evidence remains accessible.

### Target record versus comparator records

Explain target and comparison identities separately. In the historical example,
a single October 3 target had September 10 and September 8 comparison candidates.
Calling these merely 'two runs for October 3' invited a duplicate-record concern.
State comparator dates explicitly and verify the canonical target at its source;
when the concern spans an import, check both provider identity and stored identity.
Candidate counts, analysis invocation counts and actual activity counts are
three different quantities. Never present a retrieval shortlist as additional
same-day activity or as proof of physical/causal comparability.

### Fresh verification and service availability

Run canonical deterministic tests/type checks independently of the live external
probe. A combined `tests && live_probe` command may pass all code gates yet have
an overall failing exit status because the final service call failed. Capture
fresh passing code-verification evidence in its own successful invocation, then
report the live probe separately. After any final code change, rerun relevant
gates; earlier green output is not fresh evidence for the new revision.

If a live call fails, preserve its actual error and use a bounded retry when
appropriate. A successful retry establishes that invocation worked; it does not
prove stable availability or speed. Report API-only, full CLI and full specialist
answer timings as different measurements. Do not persist transient failures as
blanket claims that a provider/tool is broken, or change application code merely
to hide an external availability failure.

## Relevant live documentation

Consult current versions rather than assuming this reference fixes the API:
- https://docs.typesafe.ai/patterns/fan-out.md
- https://docs.typesafe.ai/cookbooks/rerank_typesafe.md
- https://docs.typesafe.ai/primitives/advanced.md
- https://docs.typesafe.ai/concepts/use-case-map.md

Structured instructions and criteria worked on the direct API in this experiment.
If an application's wrapper uses string-only TypeScript types, distinguish that
local type declaration from the live API contract. Verify the wire shape and
update the wrapper with tests if integration is authorized; do not infer an API
limitation from a narrow local type.
