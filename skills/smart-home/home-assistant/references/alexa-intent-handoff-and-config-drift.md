# Alexa intent handoff, answer routing and configuration drift

Use when a specialist repeatedly asks what the user already requested, a spoken
answer produces a date/shoe demand, or a verified HA change appears ineffective.
This is boundary diagnosis, not permission to replay an import or open an expired
confirmation. See `alexa-custom-skill-reprompt.md` for native dialogue mechanics.

## Preserve the operation, not merely the slots

A named intent carries meaning. Forwarding a `LogRunIntent` as only
`here is for running coach: <date> <shoe>` discards the explicit logging operation.
Fresh specialist history then cannot safely recover that intent from yesterday's
conversation. Preserve it in the current request, for example:

```yaml
text: "here is for running coach: log my run for {{ date | default('no date', true) }} using {{ shoe | default('no shoe', true) }}"
```

Keep missing slots visibly missing; do not invent a date or worn shoe. Inspect the
actual deployed slot names rather than assuming singular/plural names agree.
An authentic current LogRunIntent is distinct from a generic mention of a run.
Receipt IDs provide provenance, not independent write authorization.

Every entry intent that can return a fast question must carry its reprompt, not
just the generic query and Launch intents:

```yaml
speech:
  type: plain
  text: "{{ action_response.response.speech.plain.speech }}"
reprompt:
  type: plain
  text: "{{ action_response.response.speech.plain.extra_data.reprompt | default('', true) }}"
```

Do not add an always-on reprompt to final one-shot Yes/No results. Empty reprompts
must still close completed, refused, unprompted or expired interactions.

## Distinguish five verification boundaries

1. Amazon's deployed interaction model includes `AMAZON.YesIntent` and
   `AMAZON.NoIntent`. HA declarations alone cannot establish this.
2. The cloud relay handles request type/intent name before LogRun-specific slot
   validation. Yes/No have no date/shoe slots; they must not be rejected as
   incomplete new run requests. Preserve the HA response envelope, including
   `reprompt` and `shouldEndSession`.
3. HA maps Yes/No to the established Hermes markers and originating confirmation
   route; verify the installed declarations and actual ingress, not just examples.
4. Hermes consumes an armed answer once, restores the saved current task and
   rejects duplicate, expired and unprompted answers. Test both Yes and No with
   mocked agent/audio boundaries and compare installed files with tested source.
5. The physical Echo hears and forwards the human's answer. A Launch ACK, direct
   HA API response or passing mocked tests does not prove microphone capture.

A silent native HA `/api/alexa` Launch response can prove HA serialization, but it
bypasses the cloud relay and physical Echo. A readiness response with
`shouldEndSession: false` does not prove the response to the original physical
question had those same flags. Do not send a diagnostic Yes/No into a live armed
question: it could consume real authorization. Never synthesize a run confirmation
as a transport test.

## Diagnose the newest failure, not the previous one

Anchor each 'again/just now' report to current timestamps and the newest request
ID. Read the transport events and that request's actual specialist messages/tool
results. Separate recognition, resolver result, agent decision, delayed Launch,
final native response and answer ingress. A previous `matched` result does not
prove a fresh request also matched; a current usable pick does not need routine
reconfirmation under John's policy in SKILL.md.

If no fresh Hermes ingress exists, say exactly that. It narrows the investigation
but does not prove Alexa failed to hear the user or identify the cloud component
that rejected it. A date/shoe prompt could be slot elicitation, fallback handling
or a relay guard; require the responsible payload/code before asserting a cause.
Do not declare it Amazon-side solely because a phrase search returned no matches.

## Detect a reverted deployment before another patch

When observed request wording still looks pre-fix:

1. Re-read the live intent block and confirm SSH/config checks and the service API
   target the same HA instance/configuration directory.
2. Compare current bytes with private pre-change and proposed snapshots. An exact
   match to the original is evidence of restoration, not a failed text renderer.
3. Capture file modification time and a structural diff limited to changed paths.
   Do not print unrelated configuration values or credentials.
4. Identify the writer or restore mechanism if evidence is available. A timestamp
   or byte match cannot identify who changed it. Do not blame John or another
   agent, nor fight a potentially deliberate rollback with repeated overwrites.
5. Reconcile ownership and authorization before reapplying. Review current files
   again; a previous deployment receipt is not current-state proof.

Use a narrow repair: privately back up the original, guard against concurrent
changes, preserve unrelated YAML/comments/permissions, install atomically, and
read back exact bytes. Validate baseline and updated configuration with
`ha core check`; discover and call `intent_script.reload` when only those blocks
changed. A reload success means the service ran, not that the configuration will
remain unchanged or that a physical answer was captured.

## Safe configuration regressions

Before deployment, assert:
- Parsed configurations differ only in approved LogRun operation/reprompt fields.
- Explicit date/shoe fixtures render the explicit logging instruction.
- Missing-slot fixtures preserve missingness instead of borrowing history.
- A non-empty speech extra-data reprompt survives rendering.
- Missing/empty reprompts render empty.

After the authorized reload, re-read the installed block and use only non-mutating
or mocked-boundary checks. Do not invoke a real LogRunIntent merely to test YAML:
it is an authentic import request, not a harmless health probe. Keep software,
persistence and physical dialogue claims separate.
