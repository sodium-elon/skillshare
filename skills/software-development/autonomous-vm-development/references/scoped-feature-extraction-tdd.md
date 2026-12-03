# Scoped feature extraction and semantic classification: TDD lessons

## Scope and evidence

A worker can own only extraction/classification modules and their tests while another worker owns the shared decision client. Consume the explicit request/answer contract and runtime validators; never edit the coworker's files or add replacement production clients. Respect explicit bans on builds, installs, commits, deployment, profiles and database writes.

Use one behavioral test → observed RED → minimal implementation → GREEN, then repeat. A missing-module error is an initial availability check, not evidence that a numerical or temporal algorithm is correct. Use focused behavioral failures for subsequent slices.

## Measurement provenance and time-series testing

- Remap samples using actual descriptor `metricsIndex`, not descriptor order or a remembered array index.
- A vendor descriptor identifies a candidate channel, not a valid signal. Require finite plausible positive samples, meaningful coverage, valid timestamps and continuity. Include all-zero, nonfinite, malformed-row, wrong-index, missing-timestamp, duplicate/out-of-order timestamp and internal-gap cases.
- Coverage should account for sample cadence and supported time span; sample-count divided by duration only represents coverage for known 1 Hz data. Test slower cadence explicitly. A large sample count must not conceal a hole or duplicate timestamps.
- Prefer validated vendor power, retain Garmin power separately, and label inferred watts when metadata units are null. Do not invent CP or training zones from raw watts.
- Match lap samples to explicit GMT windows. Use cumulative windows only when elapsed timing is independently safe: pauses, missing lap durations and summary/lap mismatch can make timer-duration accumulation unsafe. Retain matched sample counts and coverage, not just a mean.
- Classify actual repeated work/recovery structure rather than enum names. Continuous 1 km laps all marked `INTERVAL` are not sprint evidence; tiny stop fragments are not repetitions. Tests need both short and longer repetitions plus ambiguous and continuous cases.
- Half deltas are descriptive, not a clinical or fitness diagnosis. Document whether they use actual samples or duration-weighted lap summaries; a lap mean cannot reconstruct variation inside that lap.

These are validation requirements and review gaps, not a claim that this session's preliminary implementation satisfied them all.

## Semantic classifier boundaries

Batch independent questions in one injected runner request. Code supplies measurements; the model supplies semantic judgments, not arithmetic. Keep explicit user intent and proposed plan separate from completed evidence. Bypass only unambiguous deterministic structure; ask a structure Choice when evidence is genuinely ambiguous. Effort must not be a raw-watts calibration shortcut.

For user notes, skip empty, nonuser and generated notes without network calls. Preserve the original text. Separate present pain, historical pain and explicit denial; exclude quoted third parties, hypothetical warnings and coach advice from the user's own symptom report. Probabilities describe mention conditions, not medical diagnosis. Enjoyment must have an explicit unknown level distinct from dislike.

Malformed responses must fail closed through runtime validators. Add rejection tests for wrong answer type, missing answers, invalid distributions, nonfinite values and unavailable runner. Deterministic fake responses test request semantics and answer handling only; they cannot prove a live model's interpretation accuracy. A live semantic evaluation requires independently judged examples and authorized API calls.

## Handoff failure to avoid

The visible session ended with a stale final reply repeating an earlier pause and 1-test result even though newer output showed both owned suites passing 9 tests and additional files implemented. Always derive the final handoff from the latest evidence. Distinguish:

1. implemented requirements;
2. latest passing targeted suite, counts and exit status;
3. warnings or verification limitations;
4. unmet requirements and integration gaps;
5. actions deliberately not taken under the worker's scope.

Do not convert a targeted GREEN into a claim of complete requirements or live semantic validation. Do not retain an obsolete denial as the current blocker after authorized progress resumes.
