# Playback evidence and truthful release closure

## Successful listening with an unverified receipt

Keep these assertions separate:

| Evidence | Permitted claim | Not established |
|---|---|---|
| HA accepts one dispatch | Request accepted/sent | Playing, correct selection, audibility |
| Fresh independent player telemetry | Echo reports a named track playing | This request started it |
| Matching command history | Request observed in history | Unique playlist identity or audible success |
| John's explicit listening confirmation | He heard the reported successful selection | Unique catalog-ID attribution |

A different fresh Alexa history entry may be a competing command or wording produced by a provider-bound search. Without the actual differing history and dispatch-time snapshots, neither explanation is proven. Preserve correlation uncertainty without erasing independently valid media evidence. Do not repair this by inventing equivalent history strings or loosening exact-command identity checks.

### Regression seam

For the mismatching-history branch, retain `status: unverified` and `reason: another_command_observed`. Include independent `playback_state`, title and artist only when all required conditions hold:

- Explicit valid timezone-aware media timestamp at or after dispatch.
- A real baseline exists.
- Media changed, or baseline was nonplaying and current state is playing.
- Current content is music, with a nonempty title.
- Command correlation and selection identity remain explicitly unverified.

Negative cases: missing, invalid, naive or stale timestamp; missing baseline; unchanged media; paused state; video; empty title. Preserve correlated rejection precedence and bounded polling. Never add a playback retry to verify this reporting correction.

Use synthetic relative clocks/baselines, labeled as fixtures rather than reconstructed incident evidence. First demonstrate lost evidence on the old branch, then exercise the installed module in a fresh interpreter with no network or device calls. A later real player snapshot supports the user's report but cannot reconstruct a missing dispatch-time baseline.

DJ's reply should report the observation and uncertainty separately. Once John confirms the music is correct, acknowledge it; do not ask for another listening test or automatically substitute music because metadata remains unverified.

## Activation: inspect execution lifetime before prescribing restarts

Trace the actual installed caller, interpreter, helper path and import. A native dispatcher may launch the helper in a new interpreter for every request. Updating a verifier imported by that helper can therefore take effect on the next dispatch without restarting a gateway. Updating an in-process plugin has a different activation requirement.

A generic installer flag such as `pluginRestartRequired` is a conservative signal, not proof of the specific loader lifetime. Explain a verified exception; do not simply ignore the flag. Changed skill files should be checked through a fresh real loader, with the tool trace inspected to prove that a read-only probe did not dispatch playback.

Record merged-source hashes, installation backup, release manifest reconciliation and fresh-process verification. Preserve personal vocabulary/aliases and unrelated runtime files. File equality does not prove resident gateway reload, and resident reload is not necessary for every file change.

## Safe restart controller versus terminal restrictions

A terminal lifecycle denial does not prove that the restart controller is broken or that an external shell is the only supported route. Inspect the current official command reference and installed native `/restart` handler. A supported user-issued chat command may drain active work, hand restart to the service supervisor and notify the requester afterward.

Do not invoke that handler with a fabricated user event, send commands as the user, conceal service control in another tool, or weaken guards to evade a denial. Tests for service detection, draining, duplicate redelivery and loop prevention verify those contracts, not actual operational restart success. New PID/start time and health remain separate evidence. If user action is required, give the smallest verified supported action once; repeated approval requests or status narration are not progress.

## Finalization with ambiguous job or task identifiers

1. Inspect the named live source first: scheduler/job API, exact task, profile or output link. Conversation history supplies context, not proof of current state.
2. A missing active scheduler entry does not establish that the job never existed. Check available completed outputs and the relevant profile before concluding that its identity is unresolved.
3. Keep cron jobs, Kanban tasks, API runs and session IDs distinct. Do not equate an unfamiliar ID with a nearby task merely because their topics overlap.
4. Verify newer task comments, open PRs and installed state. Earlier fixes may already be merged while a later false-negative reporting correction remains open.
5. With current explicit approval, finish the verified scoped repair rather than repeatedly seeking the same permission. Keep the unidentified job's lifecycle separate and request its exact notification/link only if lookup cannot resolve it.
6. A findings-only review is not release completion. Reviewers must have no task-lifecycle authority. If a reviewer marks a task done accidentally, correct the release evidence and use supported lifecycle operations; a comment does not automatically repair the task's summary or status.
7. Finish and read final independent reviews before merging or retiring their worktrees. Verify exact reviewed trees, current main, actual CI state, source installation and the execution boundary. No hosted checks means no hosted green; record the real local gates and applicable repository policy.

Final report: distinguish the repaired behavior and release evidence from any still-unresolved identifier or operational step. Never label the whole requested job finalized when its record was not found or an explicit acceptance gate remains open.
