# Native profile-scoped tool enforcement

Use when a specialist must expose one supported side-effect tool and reject generic bypasses. Consult current official Hermes plugin docs and the installed host contracts before implementing; hook status vocabulary and dispatch context must not be guessed.

## Public seams and session gate

- Native package needs `plugin.yaml` plus `register(ctx)` in its own versioned directory. Declare provided tool/hook names; do not override core tools.
- Scope registration to `ctx.profile_name == <authorized profile>` and recheck scope in the handler/hook. A missing/unrecognized profile must not activate policy elsewhere.
- Register the supported handler with `ctx.register_tool`, hooks with `ctx.register_hook`. Consume host-provided `session_id`, never a model-supplied argument or `task_id` substitute.
- In the examined host, `_tool_result_observer_fields` emitted `status="ok"`, NOT `"success"`; successful `skill_view` result JSON separately used `success: true`. Verify this contract on the current host.
- Observe public `post_tool_call` for the exact full skill entrypoint (not a reference-file load). Require matching returned name, literal boolean success, nonempty instructional content, acceptable readiness, no setup/error state, and a nonempty session ID. Parse malformed/empty/non-object JSON safely.
- Maintain in-memory session authorization under a lock. Do not accept remembered skill use, prior-session history, disk telemetry or an agent's assertion that it loaded the skill. Recheck authorization in the side-effect handler so direct registry calls cannot bypass the pre-hook. Explicitly define failed-load revocation and process/reload lifetime.

## Truthful side-effect boundary

- Invoke the existing dispatcher as an argv list with `shell=False`, timeout and captured output. Never construct a shell command from user input.
- Validate the allowed operation grammar, target allowlist and unknown fields before invoking it. Unknown targets fail closed; lack of inventory evidence is not proof of device type. For Alexa music, an office-named entity is not inherently non-Alexa.
- Require zero exit plus parsed object JSON with literal `ok is True`. Empty/malformed JSON, `ok:false`, truthy strings, nonzero exit, timeout and OS errors return explicit failure. Keep transport acceptance and physical outcome distinct: `status=dispatched` can coexist with `audibility=unverified`.
- Raw playback names/actions, generic HA services, direct dispatcher scripts, and obvious HTTP/code execution attempts should redirect to the supported tool and required skill. Test the actual public veto path, not only a string-matching helper.
- A heuristic over unrestricted terminal/code/browser input is NOT an adversarial sandbox. Encoded commands, external scripts, arbitrary HA scripts and unknown tools cannot be completely constrained this way. Strong single-route enforcement needs operator-approved capability/credential isolation; never silently remove tools or deploy policy beyond authorization.

## TDD and integration verification

1. Establish a temporary `HERMES_HOME` and isolated host manager/registry before importing execution-heavy modules. Preserve existing repo edits. Mock physical/network dispatch, not the public hook machinery.
2. Use vertical RED→GREEN slices. For a new package, a missing-package assertion establishes absence but does not replace a behavioral RED test. Once loading works, demonstrate the public directive failing before implementing its veto.
3. Exercise `get_pre_tool_call_directive` through real registered callbacks and `invoke_hook("post_tool_call", ...)` through the real host manager. Exercise the registered handler with host-provided session context. Verify unrelated tools and other profiles remain unaffected.
4. Avoid globally mocking `subprocess.run` where it can catch incidental host imports. In the examined host, registry handler exceptions imported `model_tools` for error sanitization; importing it could discover tools/plugins. Isolate home/discovery and return explicit handler failures rather than relying on the registry's generic error envelope. Prefer patching the plugin's narrow runner boundary.
5. Include session isolation, missing session, malformed skill results, wrong skill/reference, readiness/error state, raw playback bypasses, target/grammar rejection, argv fidelity and dispatcher failure matrix. Add real public host-dispatch integration under temporary home when feasible.
6. Finish manifest and docs early enough to test native loader discovery. Reserve execution budget for the FULL owning repository suite and final diff review. A targeted green file does not establish packaging or repo-wide success.
7. Report actual output and distinguish source implementation, native loadability, full-suite verification, deployment, dispatch acceptance and audibility. If interrupted, explicitly list missing artifacts and verification instead of calling the task complete.
