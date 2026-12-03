# Voice provenance and downstream import validation

## Class of failure

An HA/Alexa voice request reaches a specialist but its stateful workflow cannot complete. Separate transport receipt, human authorization, generated draft validity, external measurements and database persistence. Proving one boundary does not prove the others.

## Investigation sequence

1. Read the specialist's live gateway/agent logs around the user's newest attempt. Identify the exact API session, tool failure and final reply before proposing changes.
2. Inspect the actual session transcript for tool arguments/results. A log saying a command completed is not proof of successful persistence. Session search is secondary to live logs/state. If a freshly compacted session cannot be found through session search, use a read-only SQLite connection to the profile's canonical state.db, inspect its schema and query the exact session ID. Keep output bounded and redact credentials.
3. Read the durable task state and independent run read-back. Distinguish pending/unapproved, confirmed, running, failed and verified persistence. A failed task must not be automatically reauthorized or blindly rerun.
4. Inspect the current external payload and validator. Preserve the actual supplied values; do not substitute plausible values to get a green result.
5. After fixing a boundary, replay the real payload read-only through the remaining validation path. This catches the next blocker before asking the user for another physical attempt.

## Automatic IDs: legitimate receipts, not invented approval

A voice recording need not contain an ID. The trusted transport can generate a UUID when receiving/forwarding the request and archive its exact original text, UTC receipt time, destination profile/session and source-message ID before the specialist API chat call.

- Use a private local receipt (file mode 0600, newly created receipt directory 0700); fail closed if archival fails.
- Pass the current receipt ID/path as per-turn metadata, not spoken testimony. Keep provenance instructions static rather than inserting unique IDs into the system prompt.
- Verify the archive matches the current request before using its ID in an authorization command.
- IDs provide traceability, not permission. Preserve genuine exact-scope authorization and the normal deadline. Do not manufacture provenance retrospectively for an expired task.
- Repeated identical speech is separate input with separate IDs; a receipt ID is not automatically an idempotency key.
- Keep metadata out of original-user/run notes. Preserve the original text separately.
- Scope payload changes to the actual consumer. Do not alter music/general routing while repairing Sportscoach.

The established voice client boundary is `sessions_api.complete(profile="sportscoach")`, shared by HA Assist/Alexa and wake-word routes. Its archive lives under `$HERMES_HOME/voice/requests/`. Inspect current source before relying on implementation details.

## Signed Garmin metrics

A blanket rejection of all negative numbers is wrong for signed geography, elevation, temperature and documented deltas. Recognize exact supported field names/aliases, not arbitrary suffix matches.

A demonstrated naming gap was `avgElevation`: existing validation permitted `minElevation`, `maxElevation` and `averageElevation` but missed the abbreviated average. The narrow family is:

```regex
^(?:min|max|avg|average)?(?:Elevation|Temperature)$
```

Apply the same rule at activity-list, summary and lap boundaries. Continue rejecting negative distance/duration/speed/HR/power and elevation gain/loss. All signed values must still be finite; coordinate bounds and documented delta bounds remain separate constraints. An accepted negative elevation is not a claim that a sensor reading is accurate.

Tests should cover the observed abbreviated alias, its temperature sibling, each consumer boundary, non-finite signed values, and negative unsigned distractors such as `avgElevationGain`. Demonstrate behavioral RED before changing production validation.

## Generated coaching is a separate contract

After the numeric repair, a real-payload validation replay exposed prose in `shoeObservation.mechanicsQuality`. Preserve strict enum validation; put descriptive mechanics prose in observation notes. The main coach's workflow must list actual schema values rather than vaguely referring to a legacy document.

Observed schema values (verify current validators before editing guidance):
- effortLabel: too_easy, easy, base, steady, tempo, hard, race_effort.
- intentMatch: on_target, harder_than_intended, easier_than_intended, unknown.
- hrReliability: reliable, questionable, unreliable.
- mechanicsQuality: clean, neutral, sloppy, unknown.

Unknown is appropriate for insufficient evidence, not an automatic rewrite of every invalid label. Check all enum and summary-length bounds before the mutation command. Guidance improves the producer; it does not guarantee every future model draft is valid.

## Read-only real-payload probe

Use existing Garmin fetch/stage and feature-extraction code. Construct the normal persistence input, then inject a repository whose `transaction` method throws a unique sentinel immediately. Receiving that exact sentinel proves pretransaction validation completed without database writes. Other errors identify remaining blockers.

This technique proves input validation only—not SQL behavior, commit/read-back, approval, or a completed import. If adjusting a malformed draft in memory for the probe, state the exact adjustment. Do not modify the archived draft or failed authorization state merely to test validation. Keep fetching/staging cleanup within existing temporary-directory lifecycle.

## Activation and evidence

- Compare canonical source and installed files before deployment; preserve unrelated dirty/plugin changes. Copy only verified scope, or use the project's manifest-checked skill installer.
- The source-based Sportscoach CLI takes source changes on its next invocation; it does not require a gateway restart. A bridge-client change does require activation of its hosting gateway, with explicit restart authorization.
- Silent specialist receipt read-back can verify transport without speaker playback. It is not physical microphone/TTS verification or an actual import.
- Full deterministic tests, typecheck, source/install byte comparisons and live read-only probes prove distinct things. Report them separately.
- For an environment-sensitive test asserting an absent fallback credential, unset that credential for the test process only. Do not alter real credential configuration or hide the initial failure.
- For repeated stale verification notices, honor a direct rerun request with one fresh canonical command; report actual exit status and avoid unrelated code edits or replaying data mutations to satisfy the notice.
