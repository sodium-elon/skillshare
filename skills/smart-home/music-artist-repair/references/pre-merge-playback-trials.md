# Pre-merge playback trials and independent evidence

## Scope

Use when the user explicitly authorizes testing an unmerged, reviewed playback
change and intends to submit a new request themselves. Testing approval is not
merge/publish approval. No old command replay, unsolicited music or account change.
Check current repository policy before applying any trial exception.

## Readiness sequence

1. Read the final diff and independent review. Preserve unrelated work. Re-run
   focused hermetic tests; report external integration failures separately from
   optional-test skips, never as a fully successful live suite.
2. Inspect the INSTALLED dispatch entry point. Determine whether it imports code
   in the gateway process or launches a fresh helper subprocess. Inspect executable,
   helper path and verifier import. Fresh subprocess imports can activate the
   verifier on the next dispatch without a gateway restart; this does not prove
   other in-process consumers reloaded.
3. For an explicitly authorized narrow trial, verify the existing target against
   its recorded deployed hash and source baseline. Reject unexpected drift. Back
   it up before replacing; record authorization, source path, target path, baseline
   and trial SHA-256, backup path and unmerged status in a separate trial receipt.
4. Install only reviewed files atomically, verify hashes and import through the
   actual runtime interpreter without HA or playback side effects. Leave the main
   release manifest unchanged rather than falsely certifying an unmerged release.
5. Keep intentional trial drift visible. Later clean-main installation may correctly
   refuse it: compare the trial receipt before authorized rollback/reconciliation,
   never disable drift checks or falsify baseline hashes to make installation pass.
6. Tell the user what is test-ready and what remains unproven. Let their NEW
   request produce physical evidence; readiness/import tests are not playback proof.

## Telemetry regression matrix

Command history and media-position telemetry are independent feeds. Test:

- Fresh matching command history with explicitly before-dispatch media timestamp:
  unverified/stale, including otherwise matching song or genre metadata.
- Invalid typed, malformed or timezone-naive timestamps: inconclusive, not success.
- Matching history with unchanged baseline media: command observed/no media change.
- Explicit correlated rejection: failure precedence preserved.
- Another command's history: no false correlation.
- Stale observation followed by fresh media, rejection or timeout: bounded polling
  continues correctly, never redispatching playback.
- Missing/null timestamp and timestamp equal to dispatch: explicitly preserve the
  intended compatibility/boundary semantics rather than accidentally rejecting them.
- Named playlists: no fabricated identity from the currently displayed track.

Fresh HA last_updated or last_called does not make old media fresh. Conversely,
media stale at a later inspection does not prove it predates the original dispatch.
Preserve timezone-aware ordering and distinguish reconstructed test fixtures from
captured pre-dispatch state.

## Diagnosis boundaries

A spoken Alexa custom command containing an Apple Music playlist name is not a
structured Apple playlist-ID selection. Exact history text proves receipt of
that command text, not the resolved catalog object. Public storefront HTTP 200
proves neither linked-account entitlement nor Alexa name resolution. A prior
skill launch suggests context to investigate, not proven interception.

Keep these outcomes separate: supported transport acceptance, correlated command
history, media freshness/change, selection identity and the user's audible report.
Repairing misleading evidence classification does not establish that wrong music
selection is fixed. Never override the physical report with stale radio metadata.
