---
name: native-runtime-integrity
description: "Use when a CLI or agent tool exits with SIGILL/132 or another native crash. Isolate the failing executable, verify its bytes against the official same-version distribution, repair only confirmed damage, and prove the original application path works."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [debugging, native-crash, runtime, checksum, nodejs]
    related_skills: [systematic-debugging, test-driven-development]
---

# Native runtime integrity

## Scope

A working model reply, authentication check, version command or unit suite does not prove the user's failing tool works. Diagnose the exact application operation before changing models, gateways or application code. Exit 132 often represents SIGILL (128 + signal 4), but confirm the actual signal and which process received it.

This is a diagnostic and narrowly scoped repair workflow, not permission to replace shared executables, restart services, upgrade versions or resume historical database writes. Obtain repair authorization when it is not already explicit. Respect profile boundaries and source/release approvals.

## Static-only audit boundary

When the user requests source/receipt inspection without application execution, that scope overrides the reproduction and version-command steps below. Do not invoke the application, import its client module, run its version/help command, authenticate, read tokens or access user data merely to validate provenance. Read launcher bytes, symlinks, package metadata and hashes instead; label runtime behavior unproven.

Freshly revalidate every alleged missing executable against the actual receipt and symlink chain before carrying forward a prior alert. Distinguish the consumer's absolute launcher from optional PATH aliases. For editable Python installs, compare source manifest/lock version with installed distribution metadata, direct_url.json, .pth binding, launcher shebang and resolved interpreter hash independently: unchanged source modules can coexist with stale distribution metadata.

Use deployment receipts as the declared installed baseline, not as a waiver of latest-authoritative-main comparison. Passing old receipt hashes proves declared-scope continuity, not release convergence or loaded-memory identity. Preserve unmanaged knowledge and historical evidence; a reported discrepancy does not authorize reinstall, profile repair or receipt restamping.

See [static CLI provenance audits](references/static-cli-provenance-audits.md) for the read-only verification sequence and regression seams.

## 1. Capture the real failure

- Read the actual tool command, exit status and relevant service logs or transcript. Preserve the current request's scope; do not revive unrelated tasks.
- Reproduce once with the same working directory and executable search path. Prefer read-only operations. Do not replay a write unless its authorization and idempotency are established.
- Identify the real executable, not just a launcher: `command -v node`, then resolve its symlink with `Path(...).resolve()` in Python. Record its version, file size and SHA-256 using tools.
- Read only selected service-environment fields such as PATH; never print the whole environment. For equivalent-environment probes, pass the service environment directly to subprocess.run without logging it. Discover the live PID rather than reusing one from an old report.
- Use kernel trap messages and, if needed, `strace -f -e trace=process,signal -o <private-trace> ...` to distinguish a main-runtime crash from a child-process failure. Trace output and core dumps can contain sensitive data: restrict permissions and retention.

Complete when the failing process and original failure are observed, rather than inferred from the shell status alone.

## 2. Minimize before patching

Instrument component boundaries: environment loading, data retrieval, feature extraction, decision request and output serialization. Cache private read-only evidence with mode 0600 where authorized, so repeated probes do not repeatedly fetch remote data. Use temporary, clearly named instrumentation outside canonical source; never commit user health data or credentials.

Shrink the operation until a dependency-free expression reproduces the same signal. Compare:
- the installed runtime;
- an alternate already available runtime (diagnosis only; it may not be application-compatible);
- a verified official copy of the exact installed version.

For Node, an example arithmetic probe that exposed damaged machine code is:

```sh
node -e 'const a=133915.22900000002/934.244,b=155486.11899999998/934.2439999999999;const r=(b/a-1)*100;if(!Number.isFinite(r)||Math.abs(r-16.10786925510912)>1e-10)process.exit(1);console.log(r)'
```

This probe is an example, not a comprehensive integrity test. Keep the actual failing application command as the final acceptance test. Do not repeat identical failing commands unchanged.

Complete when the failure is isolated enough to distinguish application behavior, dependency/native-library behavior, CPU compatibility and executable damage.

## 3. Verify official same-version bytes

Do not upgrade merely because a fresh release happens to work. Test the exact installed release first to avoid changing two variables.

For an official Node Linux x64 installation, discover the actual version and architecture, then fetch the corresponding archive and manifest over HTTPS from nodejs.org:

```text
https://nodejs.org/dist/v<VERSION>/node-v<VERSION>-linux-x64.tar.xz
https://nodejs.org/dist/v<VERSION>/SHASUMS256.txt
```

Do not assume those URLs apply to a distro, custom, signed/repacked or differently architected build. Identify its actual supplier and matching artifact first.

1. Check the archive's SHA-256 against the exact manifest entry; use the supplier's signature verification when available. A manifest fetched from the same HTTPS origin is not independent provenance authentication.
2. Read the executable member from the verified archive with Python tarfile; extracting just that member avoids unrelated file installation. If extracting a full archive, use safe extraction such as `filter='data'`.
3. Compare installed executable bytes to that member. Archive checksums cannot be compared directly to executable checksums.
4. Record both executable hashes, lengths, and bounded differing-byte offsets. Re-read if needed to establish a stable mismatch.
5. Run the minimal probe against the verified executable in a temporary location, without modifying PATH globally.

Different hashes alone do not prove corruption: legitimate downstream builds, stripping and signing can change bytes. A same-distribution mismatch plus a reproducible installed-only failure and a passing official same-version copy supports a damaged/altered installation. Do not claim hardware failure, malware or an upstream runtime bug without separate evidence.

## 4. Repair confirmed damage atomically

Only after scope and authorization are clear:

- Preserve the original executable byte-for-byte in a private forensic directory, with a non-executable name and mode 0600. Verify that backup hash.
- Record the installed hash before replacement. Abort if it has changed since diagnosis.
- Prefer the supplier/package manager's verified same-version reinstall when appropriate. For a user-owned standalone binary, a replacement can be staged in the target directory on the same filesystem.
- Write verified bytes to the staged file, preserve the intended executable permissions, fsync it, and use `os.replace` to atomically replace the resolved target. Fsync the parent directory if power-loss durability is required. Never overwrite a running executable in place or replace the public symlink accidentally.
- Re-read the installed path and verify its SHA-256 against the verified executable member.
- Do not change application code or upgrade versions when restoring a damaged binary is sufficient. Shared-runtime repair affects future consumers; inventory the scope first. Existing processes can retain the old inode/mapping. Restart only specifically authorized services that actually require it; fresh tool subprocesses may need no gateway restart.

Complete when the intended on-disk target matches verified bytes and the original remains available for forensics. Do not use the damaged executable as a normal rollback candidate.

## 5. Prove end-to-end recovery and persistence

- Run the minimal red-to-green probe through the normal executable path.
- Run the original failing application command under the affected service's effective environment, using a fresh subprocess. Assert exit 0 and the expected operation/date/identity, substantive output and read-only mode where applicable. Merely printing a version or receiving any JSON is insufficient.
- Run relevant regression tests and record their actual outcomes.
- Re-check the installed hash after the application/test run. Confirm application source status remains unchanged if this was an environment-only repair.
- Save a private JSON proof with artifact URL, archive and executable hashes, backup path, differing-byte evidence, actual commands/results and scope. Retain only necessary private evidence; clean temporary fixtures, traces, downloaded archives and unused runtimes created during diagnosis.
- State whether any production write occurred, which services were restarted, whether a source release was needed, and what remains unproven.

An on-disk verified replacement survives subsequent process launches and reboots. That does not prove the original corruption mechanism is eliminated. Persistent recurrent corruption warrants a separately authorized filesystem/storage/RAM/host investigation; do not declare it fixed by reinstall alone or add unsolicited monitoring jobs.

## Pitfalls

- Repeatedly changing provider settings for a native subprocess crash.
- Treating SIGILL as proof of unsupported CPU instructions without checking executable integrity.
- Upgrading before comparing the exact official installed version.
- Treating passing unit tests as proof of live tool execution.
- Reconstructing executable or secret-bearing source bytes from redacted text output.
- Publishing private fixtures, printing full environments or casually inspecting secret-bearing core dumps.
- Claiming a run was imported because read-only analysis succeeded.
- Introducing application scaffolding or a source release for a repair that only required restoring damaged installed bytes.
