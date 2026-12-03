# Hash-bound independent source review

## Scope and prerequisites

Use for independent local candidate review with an explicit base, snapshot hashes, supplied gate logs, and a JSON report destination. Review-only authorization does not permit source fixes, staging, commits, pushes, landing, tagging, publishing, deployment, or runtime activation. Write only authorized report/evidence files. Be direct, respectful, and precise; frontend/UX polish remains a functional requirement when applicable.

Related maintenance procedures: [closeout](workspace-dependency-maintenance.md), [isolation](isolated-dependency-maintenance.md), [gate integrity](dependency-maintenance-gate-integrity.md), [migrations](dependency-migration-verification.md), [read-only policy review](read-only-dependency-policy-review.md).

## Procedure

1. Read the snapshot and inspect candidate HEAD, status, and full diff against its supplied base. Include untracked guidance files. Independently calculate every snapshot file SHA256 and every cited evidence-log SHA256. Logs matching hashes establish identity, not independent reproduction.
2. Inspect executable workflow conditions directly. Distinguish PR/main test/build jobs, tag-only artifact upload, actual publication, and deployment; do not infer publication merely from an upload step. Check bot group update-types leave majors separate, PR limits are per ecosystem, and no automerge or elevated permissions was introduced.
3. Check every release surface against the canonical project version. Source-only docs must distinguish the candidate version from existing tagged installation references. Verify copied guidance against its legitimate primary source byte-for-byte.
4. Review test repairs against actual implementation seams. A mock targeting a removed helper can make a test irrelevant. Preserve exact failure strings, negative-path assertions, and resource-reuse counts. Canonical version invariants are preferable to stale fixed literals. Inject existing fake model/audio objects as optional SDK modules for wrapper unit tests rather than requiring real devices/downloads.
5. Evaluate optional external-source skips explicitly. A portable `importorskip` is not automatically a weakened test when it replaces a machine-specific installed-runtime import, keeps assertions intact, documents a separate integration gate, and that gate is actually exercised for the candidate. Record fixture provenance and use temporary databases, never installed runtime state. If essential behavior is never tested, report a blocking gap rather than accepting a skip silently.
6. Independently execute full tests, including subprocess artifact builds, against identical disposable source. Preserve all output and real exit codes; do not deselect failures, monkeypatch gates, or suppress diagnostics to manufacture green.
7. Reverify candidate hashes after execution. Report exact hashes, base, findings, commands, exit codes, log hashes, isolation, fixture identity, skips, and limitations. `passed` must be false for blocking findings or unresolved required verification. Return the requested report path concisely.

## Runnable isolation pattern

Tests can build artifacts in-tree even when the reviewer invokes only pytest. A completely read-only source directory therefore need not be a valid execution harness. Preserve the candidate by copying source into a disposable directory, ignoring git metadata, virtualenvs, caches, and generated artifacts. Mount the copy at the original candidate path inside the sandbox to preserve editable-install mappings. Mount the original virtualenv read-only at its expected path. Verify copy fidelity for reviewed sources before execution.

On Linux with bubblewrap, use a read-only host root, writable disposable copy and HOME, temporary `/tmp`, proc/dev mounts, hidden installed runtime/profile directories, and `--unshare-net`. Start the command through `env -i` with an explicit PATH and disposable HOME; allowlist only required fixture/build variables. Ambient credential, proxy, or certificate paths may otherwise reference hidden production directories. Keep external source fixtures read-only and put them on PYTHONPATH; do not import the installed runtime just for convenience.

For offline isolated PEP517 builds, point pip to a previously populated local wheelhouse:

```text
PIP_NO_INDEX=1
PIP_FIND_LINKS=/absolute/path/to/wheelhouse
PYTHONDONTWRITEBYTECODE=1
PYTHONPATH=/absolute/path/to/read-only-host-source
python -B -m pytest -q -rs -p no:cacheprovider
```

The wheelhouse must contain the project's actual build requirements and transitives. This preserves build isolation rather than replacing it with `--no-isolation`. Network preparation, if needed and authorized, is a separate recorded step. When an initial harness fails, retain its evidence, correct only the harness, and rerun the unchanged full suite. Distinguish environment/harness failures from candidate regressions by concrete error evidence.

## Hash binding

Record a relative-path-to-SHA256 mapping for snapshot files. For stronger binding include all tracked files plus reviewed untracked source/guidance files, excluding generated artifacts. One deterministic aggregate is SHA256 over UTF-8 `json.dumps(mapping, sort_keys=True, separators=(',', ':'))`. Record the exact algorithm and file count so it can be reproduced. Recompute after testing and again after report creation; mismatches invalidate approval of prior bytes.

## Validated example

The Voice HA source-only review on 2026-11-30 independently reproduced 755 passing tests, one optional edge-tts skip, and two passing subtests. The real SessionDB title-uniqueness fixture ran; unchanged pytest artifact tests rebuilt wheel/sdist using the local PEP517 wheelhouse. The useful reusable result is the clean-environment, disposable-copy, read-only-source-fixture pattern—not any permanent assumption about a particular host path, SDK installation state, or Python wheel availability.
