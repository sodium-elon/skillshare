# Native runtime integrity and operation-level recovery

## Trigger

A previously working CLI or agent tool exits by signal, without an ordinary language traceback. A gateway can remain healthy while its child runtime is damaged. This is an investigation pattern, not a claim that any particular runtime version or machine remains broken.

## 1. Identify the failed layer

- Read the fresh request's logs and persisted tool call/result. Record the exact command, cwd, interpreter path and relevant service environment. Keep credentials out of output.
- Distinguish service readiness, model completion, external authentication, local analysis and persisted mutation. Passing one does not establish the others.
- For shell exit 132, investigate SIGILL; Python subprocess commonly reports the same signal as return code -4. Confirm with kernel logs or a bounded process/signal trace rather than treating all nonzero statuses as signal failures.
- Determine which process died. A child failure caught by application code and reported as exit 1 is different from the JavaScript/Python parent itself receiving a signal.

## 2. Minimize before patching

1. Run the exact failure once when safe; inspect effects before replaying any mutation.
2. Mark coarse boundaries using a disposable harness outside canonical source: environment loading, external fetch, deterministic extraction, semantic client call, serialization.
3. Capture only needed read-only evidence with private permissions. Replay locally to remove repeated network fetches and model costs.
4. Shrink to a runtime-only expression if possible. Compare using absolute executable paths; version strings and PATH names alone do not identify the actual bytes.
5. Test hypotheses one at a time. JIT-disabled or alternative-runtime probes are diagnostics, not reasons to persist flags or upgrade globally.

A useful numerical probe from this debugging class was:

```javascript
const a = 133915.22900000002 / 934.244
const b = 155486.11899999998 / 934.2439999999999
console.log((b / a - 1) * 100)
```

It contains no credentials or domain identifiers. A crash here localizes failure below the application, but does not by itself prove CPU incompatibility, a compiler bug or binary corruption.

## 3. Compare the same trusted release

- Discover the exact runtime version, platform, architecture, resolved executable and installation owner.
- Obtain the SAME official distribution, not merely a newer release. For Node, the release archive and `SHASUMS256.txt` are under `https://nodejs.org/dist/v<VERSION>/`; select the platform archive deliberately. Verify the archive against the official manifest before extraction, and verify signatures when available and supported by the trust policy.
- Extract to an isolated directory with safe tar extraction. Compare the installed executable's SHA-256 against the corresponding extracted executable. Do not compare an executable hash with an archive hash.
- Run the minimal reproduction using the verified same-version executable before installation. Compare file lengths and bounded byte offsets if useful; a different hash alone can also reflect a legitimate custom build.
- Only call the installed binary damaged/noncanonical when provenance and behavior support that conclusion. A few differing bytes plus same-version behavioral recovery is strong evidence, not evidence of who or what changed them.
- Prefer the owning package manager for package-managed installations. Avoid overwriting intentional custom builds or changing shared runtime versions without appropriate authorization.

## 4. Guarded persistent repair

Within authorized installation-repair scope:

1. Inventory consumers and explain shared-path impact. Restoring an executable is operational repair, not automatic permission to restart all services.
2. Preserve the old bytes in a private, non-executable forensic copy; verify its hash. Do not leave the damaged executable as an active fallback or on PATH.
3. Re-read the target and require its hash to match the inspected pre-repair hash. Abort on concurrent changes.
4. Write verified bytes to a temporary sibling on the same filesystem. Preserve intended executable permissions and ownership; verify the replacement hash.
5. Flush the file, atomically replace the target with `os.replace`, and flush the containing directory when crash/power-loss durability is required. Avoid truncating an executable currently in use.
6. Read back the installed hash. Record source URL, archive checksum, before/after executable hashes and the repair scope in a private receipt.

Atomic path replacement lets future executions load the repaired file. Existing processes may still map the old inode; decide whether any specific consumer needs an authorized restart. A short-lived child CLI launched afresh may need no gateway restart.

### Distinguish a deleted pathname from a known-damaged running inode

For a long-running consumer after atomic replacement, read-only inspection can establish stronger evidence than `readlink /proc/<PID>/exe`:
1. Revalidate the unit's current PID, cwd and executable path; avoid inspecting a reused PID from an old report.
2. Hash the readable `/proc/<PID>/exe` bytes and the current on-disk executable separately.
3. Compare both against the retained repair receipt's damaged and checksum-verified replacement hashes. A `(deleted)` suffix alone is not corruption. A mapped hash equal to the recorded damaged bytes, paired with a disk hash equal to the verified repair, establishes this specific stale damaged-executable discrepancy.
4. Keep that conclusion separate from application-source/dist mismatch, complete process-memory provenance, current request failure, or corruption origin. Do not execute the old damaged binary merely to reproduce a known signal.
5. If activation is authorized, restart only the identified consumer and verify its new PID/cwd/mapped hash plus a safe readiness contract. Otherwise hand off the exact scoped operation and evidence. For an operations-only repair, a reviewable issue with verified assignee is more honest than fabricating a source-code PR; issue assignment is not PR approval or restart completion. Retirement of a legacy consumer is a separate decision.


If same-version restoration is sufficient, do not manufacture a source patch, version pin, PR or deployment to make the repair look more substantial. Conversely, real source/launcher changes still require the ordinary reviewed release workflow.

## 5. Verify the consumer, not just the probe

- Rerun the minimal failure, then the actual failed operation using the consumer's relevant environment and cwd.
- Reconstruct environment variables privately when needed; `/proc/<PID>/environ` describes the initial process environment and may omit later application-level environment changes. Check the actual tool environment/loaders where that distinction matters.
- Validate structured output: requested identity/date, expected analysis fields and mode, not merely exit 0 or nonempty JSON.
- Use read-only analysis when diagnosing an import workflow. Do not replay confirmation or import writes solely for verification. Analysis succeeding is not proof that an import was performed.
- Run the canonical regression command, independently retain its exit status, and recheck the runtime hash afterward.
- Confirm source remains unchanged when claiming installation-only repair. Remove only scratch fixtures, traces, downloads and extracted runtimes created by this investigation; retain the scoped proof and forensic copy as appropriate.
- Final report: actual cause supported by evidence, persistent change, exact-operation result, regression result, remaining workflow state and evidentiary limits.

## Learning boundaries

The reusable lesson is to check exact-version artifact integrity before speculative upgrades or application rewrites, and to verify the failing downstream operation rather than an adjacent model reply. The successful historical diagnosis involved eight changed bytes and recovery with official same-version bytes; neither the version nor the host should become a permanent denylist. Do not infer hardware faults, malicious tampering, a responsible writer, physical voice success, successful import or recurrence prevention from this evidence alone.
