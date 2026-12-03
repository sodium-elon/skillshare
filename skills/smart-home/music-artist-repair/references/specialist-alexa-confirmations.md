# Bounded specialist confirmations through the existing Alexa skill

## Diagnose three different boundaries

When a specialist asks for confirmation over an Echo and a subsequent Jarvis
"yes" fails, independently establish:

1. The original query's source/profile/session and exact final question.
2. Whether delivery was native Alexa outputSpeech/reprompt or one-way notification.
3. Whether the attempted answer woke Jarvis, recorded audio, produced usable STT,
   and passed authorization. Wake + record + discarded does not mean a dead mic.

Alexa and Jarvis can use separate histories. Do not assume a fresh Jarvis "yes"
inherits a coach question from `alexa_hermes`. A mistranscribed short answer and
missing native listening can coexist; correcting one does not prove the other.

## Reuse the existing specialist dialogue route

Inspect `plugins/voice_stack/alexa_confirmation.py` and the real Assist handler.
A music-only eligibility guard silently excludes Sportscoach. Coach may use an
imperative such as "confirm October third is the date you want imported." rather
than ending with a question mark. Use bounded, conservative yes/no recognition;
reject open-ended prompts and unrelated profiles. Document unsupported wording
and heuristic limits instead of claiming semantic understanding of every reply.

Regex pitfall: placing a negative lookahead after an optional prefix allows
backtracking to bypass it. For `confirm [that] ...`, check open-ended starters
with a lookahead that accounts for the optional `that` before consuming it.
Include rejection probes both with and without that prefix.

### Both delivery paths must arm context

- Slow completion: preserve original request, profile, session and question in a
  generation-tagged record; relaunch the SAME Hermes Assistant skill on the
  asking Echo. Its Launch handler retrieves the question and native reprompt.
- Fast completion: arm the same bounded record and return the question/reprompt
  directly. Do not send a second notification or relaunch the skill.
- Consume one Yes/No before agent dispatch. Return it to the saved specialist,
  not the generic router. Package original request + correctly labeled
  specialist question + answer. A coach question must not be labeled DJ.
- A consumed answer's result must never arm a second confirmation, even if the
  specialist's result contains another question.
- Reject at `now >= deadline`. Launch/reprompt must not refresh the deadline.
  New requests replace/cancel old context; stale completion generations cannot
  erase or arm a newer record. Failed relaunch clears pending state and gives
  declarative recovery rather than an unanswered notification question.
- Keep the Jarvis deadline independent. If timing begins at response construction
  or arming, say so; never describe it as measured from speech completion.

## HA/Amazon prerequisites are distinct release gates

Read accessible live intent YAML before asking the user to locate it. Python
helpers on disk do not prove the route is enabled. Required wiring:

- `HermesIntent` forwards the query to `conversation.hermes`, `alexa_hermes`.
- Launch forwards the reserved launch marker, not merely a static greeting.
- BOTH query and Launch speech responses propagate
  `speech.plain.extra_data.reprompt` into native `reprompt`.
- Yes/No forward reserved markers through the same route. Their consumed-answer
  responses have no reprompt.
- Amazon's interaction model separately includes Yes/No intents.

Version complete prospective configuration and rollback instructions. Reload
only with authorization, load/verify the matching gateway handler BEFORE enabling
HA marker forwarding, and preserve the normal initial launch behavior.

The existing shared-household route does not establish per-Echo/user identity;
`last_called` is delivery targeting, not authentication. Stronger isolation is
separate scope, not an automatic reason to redesign the endpoint.

## Hermetic vertical tests

Start with a behavioral RED using the actual question shape. Then prove:

- delayed question relaunches the skill without a notification;
- fast question returns a native reprompt without relaunch;
- Yes and No reach the saved profile/session and consume once;
- a question-shaped result after an answer cannot re-arm;
- expiry at equality, stale generation, failed/missing launch target;
- a new query clears the previous confirmation through the actual handler;
- ambiguous/open-ended and unrelated-profile replies cannot arm;
- parsed prospective YAML has query AND Launch reprompt forwarding.

Run the real handler with fake agents, a private executor and synchronization
Events to control slow completion. Redirect event logs and block network/device
access. Controller tests alone do not prove callback/handler wiring. Static YAML
checks do not prove physical Echo listening. Report repo tests, built artifacts,
installed files, loaded processes, live configuration and physical capture as
separate evidence layers.
