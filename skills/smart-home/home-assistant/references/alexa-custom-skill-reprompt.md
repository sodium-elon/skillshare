# Native Alexa custom-skill dialogue: reprompt, identity, and skill relaunch

How to make a *delayed* HA-originated answer come back as a **native Alexa
dialogue** (so the Echo stays listening for a single follow-up) instead of a
one-way `notify.alexa_media` message that never captures an answer. Confirmed
against upstream HA core source, not guessed.

## The core mechanic: `shouldEndSession` is driven by the reprompt

In HA's Alexa adapter, a non-empty `reprompt` requests an open follow-up session
(`shouldEndSession: false`). This is a serialization rule, not proof that the
cloud relay preserved it or the physical Echo opened its microphone. HA maps
reprompt presence one-to-one:

- `intent_script` block has an optional `reprompt:` key.
- HA core `intent_script/__init__.py` renders it and does:
  ```python
  text_reprompt = reprompt["text"].async_render(slots, parse_result=False)
  if text_reprompt:                       # empty/None -> skipped
      response.async_set_reprompt(text_reprompt, reprompt["type"])
  ```
- The Alexa adapter (`alexa/intent.py`) reads `intent_response.reprompt` and
  calls `add_reprompt`. No reprompt → `shouldEndSession: true` (session ends).

So a conditional reprompt needs **no new Alexa endpoint** — just a template that
renders empty when there is nothing to confirm.

## Reprompt propagation through a conversation agent

`conversation.process` returns a `ConversationResult` whose `.response` is an
`IntentResponse`. To surface a reprompt string from your agent:

1. In the custom component's `async_process`, read `result.get("reprompt")` and
   stash it in the speech `extra_data`:
   ```python
   response.async_set_speech(response_speech, extra_data={"reprompt": reprompt})
   ```
   `IntentResponse.speech` is `dict[type, {"speech": str, "extra_data": Any}]`
   (verified: `helpers/intent.py :: async_set_speech` stores
   `self.speech[speech_type] = {"speech": speech, "extra_data": extra_data}`).
2. In the `intent_script`, read it back with a template:
   ```yaml
   reprompt:
     type: plain
     text: "{{ action_response.response.speech.plain.extra_data.reprompt | default('', true) }}"
   ```
   `action_response` is the `service_response` of the last action (the
   `stop` step that assigns `response_variable`); `action_response.response`
   is the `IntentResponse`; `speech.plain.extra_data.reprompt` resolves through
   Jinja's dict fallback regardless of whether `IntentSpeechType` is a dataclass
   or TypedDict.

## Important identity caveat: HA `/api/alexa` drops device/session/account

The standard Lambda → HA `/api/alexa` → `intent_script` path forwards only the
**slots**, not Amazon's `deviceId` / `userId` / native `sessionId`. Consequences:

- You **cannot prove which Echo** — or which person — issued a relaunch or a
  yes/no through this route.
- `alexa_media`'s `last_called` attribute is best-effort *delivery targeting*,
  not authorization.
- For a single-user/shared-household trust model, bounded one-shot pending state
  on the existing authenticated transport is usually sufficient. Full-envelope
  forwarding (`/api/hermes/alexa` relay that preserves the whole request) is only
  justified if strong per-Echo/per-session isolation is actually required — do
  **not** build it out of assumed need.

## Relaunching the *same* skill on a captured Echo

Alexa Media Player supports relaunching a skill by its skill ID (verified in
installed 5.16.0 source, `media_type == "skill"` → `alexa_api.run_skill`):

```yaml
action: media_player.play_media
target:
  entity_id: media_player.<asking_echo>
data:
  media_content_type: skill
  media_content_id: amzn1.ask.skill.<skill-id>
```

Capture the asking Echo entity with the **original** query (`.last_called == true`)
before the long run completes — do not resolve it after the delayed answer
arrives. A service ACK is not proof the Echo reopened its mic; that still needs a
physical test.

## Current-task isolation and confirmation continuity

Treat explicit dates and receipt metadata as current scope, not hints to search
old agent history. A new specialist task gets a fresh backend session ID AND
unique title; changing only one may still reopen an alias. Echo the HA transport
conversation ID unchanged; it is not necessarily the backend agent session.
Only a genuine continuation reuses the pinned backend session/title. Preserve
original request text/timezone/date/receipt provenance separately from the answer
event: a newly timestamped answer must not redefine what the original "today"
meant. Midnight behavior needs an integrated serialization regression, not merely
a guidance-text assertion.

Archive verification is provenance, not approval. Clarifying a shoe never changes
the requested date or authorizes another operation. Reuse a verified candidate
rather than repeatedly reranking the same uncertain transcription; its identity
still does not prove it was worn. Never fill current scope from a different run.

## Pattern: same-route bounded binary confirmation

1. Support fast native questions as well as delayed answers. Carry a fast
   question's reprompt through the existing conversation response; do not replace
   it with notification TTS. Recognition must cover real natural prompts such as
   "did you mean ...?", not only "want me to ...?". A declarative explanation
   or joke AFTER that question must not suppress capture: terminal-`?` regexes
   misroute this as notification TTS. Regress with the exact full agent reply in
   BOTH fast and delayed paths; retain rejection of open-ended/multiple questions.
   Do not treat every question as binary: open-ended questions need a different
   answer contract.
2. Hold one bounded generation-tagged record containing original request,
   actual question, saved profile, backend session/title and original Echo-target
   Future. For delayed binary questions, relaunch the SAME existing skill on that
   captured Echo rather than notifying an unanswerable question. Do not switch to
   Jarvis or resolve last_called again when processing the answer.
3. The skill Launch intent returns the currently pending question with a native
   reprompt. With no pending question, follow the actual readiness contract:
   Hermes returns ready speech AND a matching reprompt asking for a new request.
   This is legitimate skill-entry listening, not an armed yes/no confirmation.
   Unprompted Yes/No must still return NO_PENDING with an empty reprompt. Do not
   apply a blanket "no pending = no reprompt" assertion to Launch.
4. Route native Yes/No intents through the same HA conversation path. If the
   existing Hermes query route also forwards exact plain yes/no, consume them
   only against an armed current question. Do not require an incidental fixed
   HA conversation ID or reclassify the answer as a new specialist task. Preserve
   the original transport response ID and restore the saved task context.
5. Consume pending BEFORE dispatch. Refusal, expiry, supersession, duplicate or
   unprompted answers must not revive a task, redirect to old context or extend
   permission. Do not re-arm another question after the single answer when the
   contract is one-shot. Keep the configured deadline; distinguish arm time from
   measured completion of spoken audio instead of claiming they are equivalent.
6. On relaunch failure, clear pending and deliver a declarative recovery outcome,
   not another unanswered question. Use the enabled voice plugin's own HA config
   reader and bounded REST service call; do not depend on a disabled sibling
   plugin being importable in an isolated plugin namespace.

## Missing-answer boundary audit (read-only first)

A user who reports answering is evidence of a physical attempt. Missing inbound
logs do not prove silence, a closed microphone, or a particular faulty component.
Correlate only the latest request; identify the first boundary lacking evidence:

1. Original receipt → fresh specialist session → complete final question. Test
   the full reply, including trailing explanations, not a shortened idealization.
2. Delayed delivery → skill Launch → HA returns that same pending question.
   This proves relaunch and question retrieval, not answer capture.
3. HA conversation `speech.plain.extra_data.reprompt` → intent-script reprompt
   template → final Alexa JSON. Check the actual response handed to Alexa for
   nonempty `response.reprompt.outputSpeech` and `response.shouldEndSession: false`.
   Inspect the Lambda/relay if it transforms HA responses; intermediate metadata
   alone is insufficient. Do not trigger playback to obtain this evidence without
   authorization.
4. Deployed interaction model for the active locale/stage → native Yes/No
   request → correct HA intent name → reserved answer marker at Hermes. YAML
   handlers do not prove Amazon has built/deployed those intents. Distinguish a
   missing request from an observed fallback or an explicit session-ended event.
5. Hermes consumes once → saved specialist context restored → bounded result.
   Mocked handler tests prove this internal contract, not upstream listening.

A silent unprompted Yes/No probe returning NO_PENDING is only a connectivity and
fail-closed smoke test. It does not exercise an armed native answer or prove the
mic stayed open. Never replay an import, fabricate a yes, or extend an expired
question to make the audit pass. Inspect only relevant configuration/log fields;
avoid exposing complete configuration or credentials. Report each proven boundary
and the next unknown one before requesting another physical attempt.

## Caller cancellation is not worker completion

An HA timeout/disconnect can cancel the awaiting coroutine while its shielded
thread-backed Future and tool-capable API agent continue running. A finally block
that immediately releases the busy lane admits overlapping work and can lose the
first completion. Handle cancellation explicitly after submission: attach the
existing generation-aware (or consumed-answer plain) completion policy exactly
once, retain ownership until the RAW Future completes, and re-raise CancelledError
without sending a normal acknowledgment. Do not claim that cancellation stopped
writes. Distinguish worker completion from later REST/TTS delivery completion.

Regression recipe: use event-blocked fake workers against the actual handler;
cancel after startup, assert a second request stays busy with no second worker,
release the first, then assert one mocked completion on the captured target,
one ownership release and admission of a fresh request. Test both new requests
and consumed confirmation answers. Mock all HA/labeling/audio boundaries.

Avoid network I/O under the pending-state lock: publish generation-checked state,
perform external work, then recheck before transition. A synchronous Launch
handler must not block the event loop behind a delivery thread's REST call.
Treat this as a separately tested improvement, not a feature already proved by
passing cancellation tests.

## Verification ladder

- Deterministic handler tests: stale date/history distractor, real question form,
  saved profile/session/title/target, yes AND no, duplicate/unprompted/expired/
  superseded answers, fast and slow paths, cancellation lifecycle.
- Real backend, silent read-only probes: verify fresh specialist history and the
  requested date in both actual agent logs and response. Do not replay an import
  or synthesize a confirmation merely to verify transport.
- Authorized install/restart: byte-compare the reviewed artifacts, restart only
  the approved gateway, reload only the relevant HA entry if authorized, and
  verify reconnect—not just a running PID.
- Physical capture: separate explicit test through the original Echo. No service
  ACK, YAML validation, mock, or silent API probe proves that a human reply was
  actually heard. Strong device identity is still subject to the caveat above.

Note: `AMAZON.YesIntent` / `AMAZON.NoIntent` must exist in the Alexa **interaction
model** (developer console). HA YAML alone does not create them — verify before
claiming the flow works.

## Related

- `references/alexa-intent-handoff-and-config-drift.md` — preserve named-intent
  operations, entry-intent reprompts, Yes/No routing before run-slot validation,
  and inspect deployment restoration before another patch. John's no-routine-shoe-
  reconfirmation preference is in the umbrella SKILL.md; this dialogue mechanism
  applies only when an answer is genuinely necessary.
- `references/alexa-music-resolver.md` — Jev (TypeSafe) music→playback decision
  layer and command construction.
- `music-artist-repair.md` / voice-command-routing-debugging — DJ turn lifecycle
  and the 60s follow-up deadline that this native confirmation does **not** alter.