# Named playlist requests that start generic/default music

## Evidence ladder

Keep these outcomes separate: catalog resolution, command forwarding, service
acceptance, Alexa command history, fresh player telemetry, selected object and
physical audibility. Improving any one does not certify the others.

1. Read the newest DJ request, exact dispatched command, target and actual tool
   result. Follow compressed/child sessions if necessary. Do not replay playback
   to manufacture evidence. Distinguish an original receipt from quoted history.
2. Compare the source and installed helper. Verify the actual installed caller:
   a fresh helper subprocess can load a changed verifier without restarting the
   gateway. The diagnostic reason appearing in the real receipt corroborates
   execution more strongly than a fresh-process import probe alone.
3. Inspect the live HA integration handler, not only upstream development code.
   Trace `media_content_type=custom`, `media_content_id`, `async_play_media` and
   `run_custom`. Verify whether the supplied title survives each available seam.
   A preserved title at this boundary does not prove Amazon resolved it.
4. Read the installed integration manifest and independently establish the
   loaded dependency version when needed. Fetch authoritative release notes
   from the project's releases API, then inspect specific relevant fixes.
   Avoid treating search snippets, version age or a manifest requirement as
   conclusive runtime evidence.
5. Read narrowly scoped HA logs with timestamps and stack context. Separate
   command submission failures from HTTP/2 push/telemetry failures. Do not turn
   a generic stream ReadError into a demonstrated cause of wrong music. Missing
   log matches are not proof that no downstream failure occurred. Avoid broad
   debug logging without reviewing credential/PII exposure and authorization.
6. Form a falsifiable next probe at the first unobserved boundary. Direct Echo
   spoken-command comparison, account changes, integration updates/reloads and
   physical playback are distinct side effects; use existing authorization only
   within its actual scope. Do not introduce an alternate playback transport.
7. Write a regression for the demonstrated defect, implement the narrow repair,
   run focused/full checks and obtain the separately authorized physical result.
   If no cause is demonstrated, report the exact missing evidence rather than
   presenting an update or title rewrite as the fix.

## Retest interpretation

An observed receipt such as:

```json
{"status":"dispatched","playback_verification":{"status":"unverified","reason":"command_observed_no_media_change","command_observed":true,"selection_identity":"unverified"}}
```

can prove that improved diagnostics were exercised while playlist playback still
failed. A report of default Apple Music starting is more specific than 'wrong
playlist', but does not identify a track, resolved media object, skill or fallback
mechanism. Stale radio metadata cannot override the user's listening report.

`custom` is a natural-language request, not a structured Apple playlist-ID
selection. Public storefront page existence is not linked-account entitlement or
Alexa name resolvability. A track's membership in a playlist is supporting evidence,
not unique playlist identity; absence from an incomplete list proves nothing.

## Historical investigation example, not a prescribed update

In the December 2026 investigation, the live integration manifest identified AMP
5.16.0 with an AlexaPy 1.30.0 requirement. A current releases API response showed
AMP 5.24.1. HA logs contained an AlexaPy HTTP/2 ReadError; live source forwarded
the entire custom command to `run_custom` asynchronously. Later release notes
included history/sample handling changes. These were investigation leads only:
no version upgrade was tested, no loaded-library version was established, and
no fix for the wrong named-playlist selection was demonstrated. Re-discover all
versions and assess current evidence; do not retain these as environment facts.

## Handoff consistency

A pre-merge trial changes the truth of earlier 'source-only' summaries. Append
scope, activation receipt, installed hash, rollback location and the user's retest
outcome to the shared task. Do not mark the original incident complete because
review passed or failure reporting improved. Keep diagnostics acceptance separate
from the user-facing playback acceptance criterion. See
`pre-merge-playback-trials.md` for trial installation and regression details.
