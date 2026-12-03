# Native Alexa delayed-question continuation

## User correction and architectural default

John expects a follow-up through the SAME existing Hermes Assistant skill and forwarding used by `open Hermes Assistant`. Prefer reuse before proposing a new endpoint, Lambda change, skill or identity framework. This is an approach preference, not proof that a particular reuse implementation works.

Keep two policies separate:
- Jarvis: hard 60-second follow-up window from the initiating wake; replies never renew it.
- Delayed DJ question: explicitly authorized ONE short answer-only exception through the **Echo/Alexa mic**, not Jarvis. Do not reopen general conversation or silently weaken the Jarvis deadline.

## Diagnose the actual transport first

1. Find the exact request in voice events: `source=ha_assist` is not a Jarvis recording. Correlate native ACK, specialist completion, outbound speech and any later incoming answer.
2. Inspect accessible HA configuration before asking the user for cloud plumbing. In a standard custom-skill setup, examine `intent_script` launch entry (skill/application ID), query handler, `conversation.process` agent/conversation ID, reprompt, Yes/No, Cancel/Stop and SessionEnded handling. Keep credentials out of output.
3. Read the specialist's actual final text. Verify it asks a yes/no question rather than inferring this from a topic label.
4. Separate native Alexa `outputSpeech` from delayed `notify.alexa_media`. Notification speech does not establish a native skill listening session. Absence of an incoming answer is not proof a recorder captured and rejected it.

In the investigated configuration, a response-only replay of the existing LaunchRequest returned `shouldEndSession: true` while saying “Hermes is ready. What would you like to know?” There was no reprompt. This verified the HA response, not the external forwarding service or physical Echo behavior.

## Safe response-only replay

Only replay an inspected launch handler whose actions are speech-only. Never replay a music query, YesIntent or action-bearing handler against production as a supposedly read-only test.

- Use the existing authenticated HA `/api/alexa` endpoint with a synthetic LaunchRequest, configured application ID, unique request/session IDs and current timezone-aware timestamp.
- Fetch JSON to the diagnostic client; do not send it to an Echo or call notification/playback services.
- Inspect `response.shouldEndSession`, `response.outputSpeech` and `response.reprompt`.
- Read live configuration first: a launch handler can acquire actions over time. If it is no longer speech-only, use an isolated fixture instead.

No credentials, device speech, mic capture or physical success may be inferred from the replay.

## Existing-route assessment before migration

Evaluate this smallest candidate before building a full-envelope relay:
1. Keep the existing skill and forwarding route.
2. Hold one bounded pending DJ reply/question with original request and specialist context.
3. If the original Alexa turn has ended, invoke the SAME skill on the intended Echo through a documented launch mechanism.
4. Let its existing launch handler retrieve and speak the pending question as native skill output with a reprompt.
5. Route a single Yes/No through the existing handler into the preserved specialist context; consume it before dispatch and clear on expiry/cancellation/new request.
6. Preserve ordinary initial launch behavior when no pending reply exists.

This is an assessment recipe, NOT a verified implementation. Adding a reprompt to the early “On it…” ACK does not keep Alexa waiting indefinitely for a slow agent. A native launch reprompt and delayed skill re-entry are separate boundaries.

Identify the required isolation explicitly. A single-user household pending-turn design and a device/session-bound multi-user design have different requirements. HA's inspected standard `/api/alexa` intent handler forwarded resolved slots, not the full Alexa envelope. That prevents strict device/session binding through YAML alone, but does not itself establish that endpoint migration is necessary for the user's requested scope. Explain the actual ambiguity or stale-answer risk; do not invent requirements to justify extra architecture. Do not use `last_called` as proof of who authorized an answer.

## Platform facts and authoritative sources

- Alexa sessions: https://developer.amazon.com/en-US/docs/alexa/custom-skills/manage-skill-session-and-session-attributes.html
- HA Alexa intent source: https://github.com/home-assistant/core/blob/dev/homeassistant/components/alexa/intent.py
- HA custom-skill guide: https://www.home-assistant.io/integrations/alexa.intent/
- Alexa Media Player wiki: https://github.com/alandtse/alexa_media_player/wiki (custom commands and triggering a skill sections)

Recheck current docs/source. In the inspected HA implementation, `AlexaIntentResponse` defaults to ending the session; `add_reprompt` keeps it open. Native outputSpeech/reprompt lets Alexa sequence speech and listening. A reprompt provides bounded native listening, not indefinite session retention.

Alexa Media Player documents custom commands and direct `media_player.play_media` skill launches with `media_content_type: skill` and a skill ID. Documentation and HA service acceptance do NOT prove that the installed version, invocation, target Echo or skill reopened and captured speech. Do not invent notify flags, force arbitrary mic state, or claim a launch is physically verified.

HA Yes/No YAML handlers do not establish that `AMAZON.YesIntent` and `AMAZON.NoIntent` exist in the external Alexa interaction model. Inspect the model when accessible; otherwise label its state unknown and provide precise conditional setup steps, not claims of absence.

## If a full-envelope relay is demonstrably required

Preserve ASK validation and account-linking authentication. An HA-authenticated custom route is not an unauthenticated public ASK endpoint or a substitute for Alexa signature validation. Validate configured skill, required user/device/session fields, request freshness, replay IDs and envelope size according to the chosen isolation scope.

Test the complete vertical path:
1. Route registration is invoked during component setup and is idempotent across reloads.
2. No stale bridge instance survives reload/unload.
3. Full envelopes have unique transport correlation IDs.
4. WS receiver admits native envelopes even when ordinary Assist text is empty.
5. Native handling precedes ordinary text/domain routing.
6. Native response survives serialization unchanged.
7. The existing skill transport actually points at the tested route, if a route change was authorized.

Registering a helper without calling it from setup, or testing a controller while the existing empty-text guard rejects its envelope, is incomplete integration.

## State, concurrency and validation

- Bound pending work, response size, delivery lifetime, answer lifetime and replay cache.
- Carry original request, question and specialist session/profile; scope identity to verified requirements.
- Consume an answer before launching work; ambiguity/outage never re-arms.
- Invalidate on cancellation, expiry and new requests before slow routing.
- Token-scope both completion and error cleanup: stale workers must not erase newer pending turns.
- Release acquired capacity if executor submission fails.
- Slow network delivery must not run on the event loop or while holding a dialogue-state lock. Done callbacks may execute immediately when registered against an already-completed future.
- Recognize genuine yes/no questions conservatively. A question mark alone is insufficient: “Which artist?” cannot safely consume “yes.”
- A deadline started during response construction includes speech time. Do not advertise it as measured from actual speech completion without a verified event.

## Verification and reporting

Use vertical RED→GREEN slices and reserve execution budget for the full hermetic suite, prospective configuration/rollback artifact and independent review. Partial helper/controller green is not completion.

Keep all tests isolated from HA actions, Alexa notifications, playback, mic capture and production voice logs. Separate evidence for HA response JSON, transport round trip, staged code, deployed code and physical Echo capture. Only a controlled physical test can establish that DJ's question ended, the intended Echo listened, one answer reached the right context, and listening then closed.

When blocked, identify the exact unverified boundary. Avoid repeated status-only messages and requests for the user to locate configuration already accessible through the existing HA setup. Never promote a documented launch candidate or untested simplification into a claimed fix.
