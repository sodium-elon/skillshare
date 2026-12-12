# Long-running playback repair: ownership and readiness

## Failure pattern

A repair can stall even when individual investigations are accurate: a reviewer
changes the parent task's lifecycle, approvals arrive after a worker stops,
comments are mistaken for resumed execution, and automatic decomposition repeats
already-finished audits. Notifications then deliver reports without an owner
advancing the original acceptance criterion. The user experiences silence and
repeated explanations instead of a fix.

## Operating checklist

1. Inspect the authoritative task/run store and latest request evidence. Check
   state, run ID, worker PID/liveness, last meaningful activity and session tied
   to that run. Historical sessions and heartbeat timestamps alone are not proof
   of current causal progress.
2. Reconcile approval scope before dispatch: source changes, installation,
   restarts, read-only account/log inspection and physical playback are distinct.
   Store approval in the handoff AND ensure the executing worker reads it.
   For a stopped worker, use the supported continuation transition and verify the
   new run; adding a comment alone is insufficient.
3. Keep reviews read-only and free of inherited parent lifecycle authority.
   Review findings return to the owning agent; they do not complete/block its
   broader repair. Inspect unexpected transitions before spawning replacements.
4. Check whether a decomposition has a real dependency path to new evidence.
   Do not fan out more catalog/telemetry/guard reviews when they cannot answer
   the unresolved provider-selection question. One owner should synthesize what
   is already known and name the next falsifiable observation.
5. Surface a missing evidence boundary immediately. Consent already granted is
   not missing consent. A signed-out activity page requires an authenticated
   view or a redacted screenshot, not another approval for the same read-only
   inspection. A safety-tool denial requires its supported approval mechanism,
   not a renamed command or another agent as a bypass.
6. Configure delivery to the verified originating conversation and topic. Check
   subscription ownership and terminal-event semantics. A subscription does not
   guarantee that work remains active or that terminal means ready for testing.
7. On an ETA request, check live state first. Give a supported next decision
   point, or the exact user action blocking it. Do not invent a completion time
   or let honest uncertainty become repeated status-only turns.
8. Declare READY FOR USER PLAYLIST TEST only with an evidence-backed,
   selection-relevant correction and verified authorized activation. Describe
   expected outcome and ask for one user-initiated test. Software recovery or a
   new diagnostic reason alone does not establish a selection repair.

## Evidence distinctions illustrated by a wrong-playlist investigation

- Exact spoken command reaching Alexa history does not prove which catalog
  object Amazon resolved.
- Restored metadata that now agrees with the user's wrong track is diagnostic
  progress, not successful playback selection.
- An observed personal-station label supports a fallback hypothesis; it does
  not prove Amazon's internal handling.
- A capture-only reproduction showing a customer-ID argument is dropped is a
  local defect demonstration. It is not incident causality until the relevant
  login/device/provider ownership relationship is established.
- When the decisive expanded activity entry is unavailable, request that entry's
  transcript, Alexa response and resolved item/provider if displayed. Do not
  request credentials or generate another failed playback merely to obtain it.

## Closure language

Use one of: implemented/source-only; activated/awaiting user test; physically
verified; blocked on a named evidence/action. Keep original selection acceptance
open when only telemetry is repaired. If a worker stopped, say so plainly and
fix ownership instead of describing a comment as an active consultation.
