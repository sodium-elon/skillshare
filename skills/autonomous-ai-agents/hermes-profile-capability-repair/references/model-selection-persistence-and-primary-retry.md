# Model selection persistence and primary retry

## Diagnostic method

1. Inspect the original target profile, not default-profile session history: parse only non-secret `model`, `fallback_providers` and delegation fields from config; inspect latest first-call and fallback-activation records.
2. Distinguish configured primary from active model, automatic fallback, saved conversation overrides and credential-pool cooldown. The client class name `OpenAI client` does not prove OpenAI is the provider; inspect provider/base URL/model fields.
3. Record config mtime and correlate it with `switch_model`, `Model switched in-place`, and gateway journal records. Mtime alone is not attribution.
4. Inspect installed gateway command implementation. In the observed version, `gateway/slash_commands.py::_handle_model_command` documented default persistence and `--session` opt-out. The picker callback wrote `model.default` and `model.provider` through `save_config`. Inspect current source rather than assuming these semantics remain unchanged.
5. Query the target profile's read-only state.db for model-switch notices and session overrides. These supplement runtime logs; they do not replace them. Limit message excerpts and never dump credentials or full stored system prompts unnecessarily.
6. Report proven mechanism separately from unknown actor/intent. A picker-path stack trace plus matching switch/config timestamps supports persistence through that path, not a claim that an LLM autonomously promoted fallback.

## Worked evidence pattern

A Sportscoach investigation found primary DeepSeek Flash/OpenRouter and fallback DeepSeek Pro/OpenRouter in config. First-call logs confirmed Flash was used directly. A later explicit fallback-activation line showed Flash → Pro after an OpenRouter 402. That later credit failure did not explain why OpenAI was absent from the original chain.

Earlier logs showed an in-place GPT/OpenAI Codex → DeepSeek Flash/OpenRouter switch matching config mtime; the gateway journal referenced the interactive picker handler. Both mechanism and timing were evidenced; the actor and intended permanence were not. Two models on the same credit-limited backend also provided no independent fallback safety net.

## Required behavior for John

- Canonical primary remains separate from temporary model selection and automatic fallback.
- More than 24 hours since the last user instruction means the next request tries primary first, even on an existing conversation.
- Background work, assistant/tool activity, process restarts and automatic fallback must not refresh that user-instruction clock.
- If primary fails again, fallback remains available without changing canonical config.
- A newer explicit permanent-primary change wins over old defaults.

Implementation must establish how the deployed gateway timestamps user instructions and persists temporary state; do not invent an existing configuration knob. Cover typed and picker entry points, caches and saved session overrides. Clarify any genuinely unresolved boundary semantics before a speculative patch.

## Verification matrix

Use temporary homes and an injected clock. Cover temporary override before the boundary; expiry strictly after the requested boundary; resumed and restarted sessions; no clock renewal from background/assistant/tool activity; successful primary recovery; renewed primary failure with working fallback; unchanged canonical config; explicit permanent changes; independent profiles/chats; both typed and picker paths. Prove actual live invocation separately after authorized installation/reload.

## Delivery pitfall

The investigation recorded policy in memory but did not implement or deploy expiry enforcement. Do not present this reference, a preference write, a plan or passing isolated tests as a completed runtime repair. When authorized to fix, finish source → tests/review → authorized install/reload → scoped live invocation, or state the exact remaining boundary.
