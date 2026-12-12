# Playlist research, session readiness, and provider-bound dispatch

Use when DJ finds a real Apple Music playlist but fails to send it, sends unrelated
music, or is asked to change approach through her skills. These are separate
boundaries; do not repair all of them at once.

## 1. Start with DJ's workflow, not an infrastructure detour

John's correction: DJ must search online and CONFIRM the actual playlist on Apple
Music BEFORE requesting playback. Inspect the owning `music-domain` skill and the
actual current-turn trace first. Existing instructions may already require lookup;
do not falsely describe missing research as the proven cause.

Required sequence:

1. Search for candidates satisfying the current language, era, mood, and exclusions.
2. Open the live Apple Music page, not just a search snippet or remembered URL.
3. Retain exact title, curator, final URL/stable playlist ID, public storefront,
   and visible track/artist pairs. State whether the listing is partial or complete.
4. Check fit before constructing the spoken command. Do not equate public page
   country with the subscription storefront, or one year with an entire decade.
5. Send through the sole guarded playback tool only when the current request
   authorizes playback. A research-only probe never authorizes a speaker test.
6. Compare actual returned title/artist and John's report with the evidence.

No confirmed current-request evidence means no playlist dispatch. Research another
candidate or explain lookup failure; never invent a playlist or silently replace it
with radio, default music, a song, or an album. For a broad recommendation, do not
keep retrying a failed candidate simply because its public page exists. Preserve
bounded recovery and explicit exact-title test exceptions in the current skill.

Public existence is NOT proof Alexa can resolve a name. In the observed failure
class, DJ really did search and open a valid page, yet the device reported unrelated
tracks. Once that trace is established, more skill prose is not proof of a selection
repair. Preserve the distinction between workflow correction and downstream behavior.

### Skill-change verification

- Edit the versioned source and apply only the authorized installed skill changes.
- Compare source/installed files first; preserve legitimate installed-only incident
  guidance and helpers instead of replacing the whole skill tree.
- Instruction-contract tests are not executable playback coverage.
- Use a fresh actual-DJ read-only probe to load the installed skill, search, open a
  page, and report real evidence. Inspect its actual tool trace for zero dispatch,
  HA, preference/lifecycle writes, or other mutations. A model's summary alone is
  not verification.
- Skills can be reloaded without restarting a gateway. Do not describe a probe as
  audible playback success or promise the next physical attempt must work.

## 2. Readiness denial after conversation compression

Symptom: DJ shows a successful full `skill_view` result but
`music_playback_dispatch` says to load `music-domain` in this session.

Investigate before restarting or changing guards:

- Inspect the real full-load result: success, availability, nonempty content,
  required setup satisfied, and exact skill identity.
- Check parent/child session lineage and compression end reasons.
- Compare tool-call IDs in both sessions. Identical IDs can prove that a displayed
  load was copied into the compressed transcript rather than executed there.
- Session-scoped in-memory readiness need not migrate with the transcript.
  A fresh-process test passing is not, alone, proof the gateway has stale code.

Supported recovery belongs in DJ's operational skill:

1. Only for the explicit readiness denial that occurs BEFORE transport, perform a
   real `skill_view(name="music-domain")` without `file_path` in the current session.
2. Retain current catalog evidence and retry the same verified command once for
   the CURRENT authorized request.
3. If still denied, stop and report the exact denial.

A reference-only load is insufficient. Never disable readiness, use an alternate
transport, revive an old request, or retry ambiguous timeouts/accepted dispatches.
Those may already have played.

Regression: real host loader plus registered plugin, mocked subprocess transport.
Load in session A; dispatch in new session B must fail with zero sends; actually
reload in B, then dispatch must send once. Also retain other-session isolation,
normal turn continuity, malformed skill-result denial, and direct-tool blocks.
A separate read-only DJ probe checks that the installed instructions describe this
recovery; it does not exercise a physical dispatch.

## 3. Provider-bound playlist search: an authorized experiment

When catalog research succeeded and dispatch happened but the Echo reports wrong
music, inspect the installed AMP branch and the exact pinned AlexaPy implementation.
Do not infer behavior from current upstream alone.

In the inspected AMP 5.24.1 / AlexaPy 1.40.0 implementations:

- `media_content_type: custom` calls `run_custom`, emitting `Alexa.TextCommand`
  with the whole spoken command.
- A provider music type is passed to `play_music(provider_id, search_phrase, ...)`,
  which emits `Alexa.Music.PlaySearchPhrase` with structured `musicProviderId`,
  `searchPhrase`, and the selected customer ID.
- The inspected `run_custom` did not forward its supplied customer ID. That is
  an observed implementation defect, NOT evidence it caused a particular incident;
  establish owner mismatch before making that attribution.

An explicitly approved PLAYLIST-ONLY trial can retain the same guarded tool, helper,
HA endpoint, and target while translating the supported external command:

```text
Play the playlist TITLE on Apple Music
        ↓ inside the existing helper only
media_content_type: APPLE_MUSIC
media_content_id: playlist TITLE
```

This binds the provider, NOT the Apple catalog playlist ID. It remains a search
query; neither this documentation nor mocked tests establish that Alexa selects
correctly. Do not make this a universal default or add an alternate agent tool.
Inspect current versions and obtain scoped activation approval first.

### Required regression and activation gates

- RED: capture the old generic payload for a named-playlist request.
- GREEN: exact supported named-playlist forms use the structured provider and
  playlist query; accented/non-ASCII titles survive.
- Keep song, album, artist, genre and shuffle payloads unchanged.
- Exactly one service dispatch; no generic-command retry/fallback on failure.
- Preserve the original external command in the receipt and conservative verifier.
  Provider-search history may be worded differently: lack of correlation stays
  unverified. Never weaken evidence matching merely to make a trial look successful.
- Run focused and full isolated suites, retaining real failures/skips. An optional
  external test skipped for isolation is not proof that external service works.
- Finish/retrieve any required independent review before claiming it passed;
  dispatching a reviewer is not review completion.
- Validate the installed baseline against source/release records, reject unknown
  drift, back up only the approved helper, atomically install it, verify hashes,
  and record intentional pre-merge trial drift separately from the release manifest.
- Import the INSTALLED helper in a fresh process and capture its actual payloads
  with network/HA transport fully mocked. Prove playlist change, nonplaylist
  preservation, and original-command receipt/verifier behavior.
- Inspect the caller: if it launches the helper fresh per dispatch, this change
  needs no gateway restart. Do not generalize that to in-process plugin changes.

End with READY FOR USER TEST, not FIXED. John initiates playback when that is his
chosen permission scope. Correct requested music physically confirmed by him is
still the acceptance gate. Never turn improved diagnostics, recovered readiness,
cleared stale metadata, or a provider-bound mock into a completed selection repair.

## 4. Keep ownership and communication honest

An old blocked worker, new comment, notification subscription, or review assignment
is not an executing repair. Reconcile current task/run/session before status claims.
Carry granted permissions into actual worker context; do not ask for them again.
Avoid repeated decompositions and diagnostic-only audits when they cannot answer
the unresolved selection question. Report a precise blocker immediately rather
than an apology/status loop, invented ETA, or another blind physical retry.

## 5. Entry-point parity and release closure

Treat these as independent acceptance gates:

- Telegram request: DJ research → skill readiness → guarded dispatch → physical
  outcome confirmed by the user.
- Alexa/Hermes request: microphone/transcription → specialist classification →
  DJ → the same research/readiness/dispatch path → physical outcome.

After one entry point works, test the exact equivalent transcript through the
actual classifier with dispatch disabled. Capture its real profile decision,
not a mocked verdict. Inspect the relay's target profile and helper ownership.
If an import resolves to a source checkout, explicitly verify its equality with
installed code; do not call it a live resident-gateway execution. A successful
classifier probe proves routing only, not microphone capture or audible playback.
Native Alexa music commands outside the Hermes skill bypass DJ entirely. Do not
redesign that route just to demonstrate parity inside the existing Hermes entry.

For an authorized multi-repository commit/merge/restart:

1. Inventory dirty source and legitimate installed-only procedural guidance in
   the application, integration and shared skill-library repositories. Version
   skill references, not private artist vocabulary, aliases, listening records,
   credentials or runtime snapshots. Preserve known installed helpers.
2. Use isolated feature worktrees and exact path staging. Inspect applicable
   package/version policy on current remote main; absence of an applicable
   manifest is not permission to invent one or bump unrelated packages.
3. Run canonical tests AND CI formatter/linter/build gates. Following a push,
   identify the new head SHA/run ID before watching CI: an immediate PR check
   query can still expose the previous failed run. Never merge against that
   stale result; confirm the latest head's successful checks.
4. Retrieve and evaluate every required independent review of the final combined
   diff before merging. Prior approval of one helper does not review newly added
   verifier/test changes. Do not retire a worktree while a reviewer still reads
   it. If work must pause for asynchronous results, report that honestly rather
   than merging early or implying review completion.
5. Verify requested reviewer assignments by reading GitHub back. If a repository
   rejects a request because the reviewer is not a collaborator, record that
   precise limitation; do not silently grant access, fabricate approval or claim
   assignment. Keep explicit user merge authorization separate from GitHub review.
6. Read back actual merged state. Reconcile primary main checkouts losslessly:
   inspect residual differences, back up owned dirty files, preserve unrelated
   changes and avoid blanket resets. For a squash-merged branch, require verified
   merge plus tree/patch equivalence before deleting its local branch/worktree.
7. Use the clean-main source-owned installer. Already-matching trial files may
   need no recopy but still require their release manifest to point at the merged
   source. Verify all managed files and preserve profile-private extra references.
8. Activate only authorized owning services through a supported control context.
   If that context rejects service control, retain an explicit external activation
   handoff; do not disguise the same action via scripts, scheduling or another tool.
   This is a scoped activation boundary, not a permanent tool-capability claim.
9. Read back new process identity/start time, health and required tool exposure.
   Existing active services with unchanged identities prove continued operation,
   not a restart. Report merged, installed, restarted and physically tested states
   separately, and do not close an outstanding gate with green unit-test counts.
