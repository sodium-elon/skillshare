# Current-only workflow retirement and recurrence prevention

## Trigger

A replacement must completely retire an old workflow, an agent still consumes obsolete guidance after a successful migration, or the user asks why drift was missed and how to prevent recurrence.

## Failure classes to separate

1. **Wrong canonical contract:** source, installed files and manifest agree, but source still requires obsolete instructions. Hash convergence cannot establish semantic correctness.
2. **Incomplete acceptance:** a successful transport/authentication probe was used to close guidance, packaging or activation requirements it never exercised.
3. **Installer blind spot:** source-deleted managed files remain discoverable; an installer drops their manifest entries without deleting them, losing ownership evidence.
4. **Later installed-only learning:** useful new instructions or references appear after release. Preserve and reconcile them; they are not proof the original legacy files reverted.
5. **Monitoring versus enforcement:** a daily byte comparison can detect later differences but neither validate every source policy nor prevent writes.

Do not label all these as one unexplained drift event or speculate about a writer from modification times.

## Forensic inventory before repair

1. Resolve canonical repository, authoritative release branch, installer and actual consumer profile.
2. Traverse entrypoints, inbound links, supporting references, scripts, command examples and **runtime-generated mandatory source catalogs**. Static Markdown links are not the entire knowledge graph.
3. Inspect relevant historical source and tests. A legacy reference can be explicitly required by installer validation and tests; correcting the contract may require inverting old assertions, not only deleting a file.
4. Read previous acceptance code and reports. Record what each check actually proved; an authenticated retrieval probe is not a coaching-reference or retirement test.
5. Compare source, installed inventory and complete ownership manifest. Preserve byte-exact backups outside active discovery; classify local learning, formatting changes, historical snapshots and executable instructions separately.
6. Inspect the existing monitor's declared contract and actual reports before claiming it failed. A later mismatch may already have been detected without being repaired. Detection, delivery, acknowledgment and remediation are distinct.
7. Identify exact review/release authorization. Keep changes in a sibling worktree, not only in installed copies. Separate original defects from newer findings.

## Current-only repair

- Curate useful domain evidence into current references, not a verbatim renamed legacy document. Preserve raw personal examples privately when reusable policy can be generalized without publishing sensitive records.
- Remove superseded operational files and inbound links, including historical executable recipes from active discovery. Git history can retain earlier versions without serving them as instructions.
- Update generated runtime catalogs and their real consumers alongside static skills and installer requirements.
- Ensure every supported CLI example carries its actual credential-file/token-store contract. Parent env parsing does not automatically configure a subprocess.
- Preserve target identity/date, authorization, transaction and read-back safeguards. Unsupported context is explicitly unavailable, never fabricated or obtained through a retired route.
- Preserve useful newer learning in reviewed canonical source and link it from the relevant entrypoint. Retain valid scientific uncertainty/raw-measurement safeguards when reconciling newer prose.

## Installer contract and regression matrix

Use temporary source/profile trees, never production records. Verify the complete **source inventory + installed bytes + manifest keys/hashes**. Missing metadata is not equivalent to a verified installation.

Required checks:
- Fresh current references install without retired files; repeat install/verify is idempotent.
- An unchanged manifest-owned retired file is safely removed; verification rejects still-present retired managed remnants.
- Divergent managed content causes refusal before any copies, deletions or manifest writes.
- Missing, incomplete or stale manifest metadata causes read-only verification failure, even if installed source files match.
- Discoverable unowned supporting files under source-owned skill roots require reconciliation. Preserve them and fail safely rather than certify or overwrite them. Classify recognized inert backups and generated caches separately from active knowledge.
- Managed paths cannot escape approved roots; symlink handling cannot delete external content.
- Missing required current references fails before effects; the actual loader can discover all linked support files inside its sandbox.

To prove **preflight before all mutation**, queue an early canonical update and an unchanged retired-file deletion, then introduce a later unmanaged/divergent file. Assert refusal leaves every installed file and manifest unchanged. A fixture with nothing queued cannot detect an accidentally late guard.

Normal adoption is appropriate when released source already equals installed bytes. For reviewed intentional differences, preserve/hash-check the exact old target before the narrowly authorized replacement, then use the normal installer. Never disable divergence protection globally.

## CI and semantic acceptance

Put installer regressions in the checked-in hosted workflow, not just the local closeout. In a mixed-language project, JavaScript tests do not automatically execute Python installer tests. Guard the workflow invocation from another already-running gate where practical, so dropping the Python step is visible.

Run existing source-policy/reference-graph tests against unsupported executable directions, current required references and actual runtime-generated source resolution. Portable CI checks and host integration probes remain separate. A static unit assertion is not proof the kernel enforces it. Verify hosted steps succeeded on the exact published head.

## Scoped native write prevention

When one native service owns a repository-managed skill installation, first assess its existing write/staging mechanisms. Prefer a bounded operating-system boundary over introducing broad core APIs or keyword-only shell screening when it meets the need.

A systemd **user-service** pattern that must be capability-tested on the actual host:

```ini
[Service]
PrivateUsers=yes
ExecStartPre=/usr/bin/python3 -B /resolved/canonical/scripts/install-skills.py --verify
ReadOnlyPaths=/resolved/managed-skill-a /resolved/managed-skill-b /resolved/install-manifest.json /resolved/canonical/skills
```

Use real resolved paths and the project's existing installer. Include every source-owned skill and manifest; scope the drop-in to the intended service. Preserve writable task state and a documented learning-proposal directory. Operator release installation happens outside that service namespace. Keep the unit and its tests in canonical source.

This is not a hostile same-UID sandbox: operators or another service can intentionally modify files or service configuration. Do not claim absolute prevention. A read-only refusal is not permission to route around it with another tool, shell or service.

### Actual-host proof, without production mutation

Use a temporary fixture and controlled transient user service with the same properties:

```text
systemd-run --user --wait --pipe --collect
  --property=PrivateUsers=yes
  --property=ReadOnlyPaths=<fixture-managed-paths>
  <existing-python> <bounded probe>
```

Pass subprocess arguments as arrays. Prepare original fixture files outside the namespace; inside it verify reads succeed while create/overwrite/delete/rename attempts fail and bytes remain unchanged. Verify proposal writes still succeed. Exercise the installed skill-management implementation under an isolated HERMES_HOME, not only raw filesystem calls.

Test startup verification too: matching inventory starts the test main process; a stale manifest prevents it from starting. Keep fixtures, subprocess output and cleanup bounded. Do not write into real managed files to test a refusal.

### Activation is a separate deliverable

After required exact-head GitHub approval and release-main synchronization, perform only the authorized installation and target-service restart. Compare the installed drop-in with released source. Correlate the new PID with actual `/proc/<pid>/mountinfo` read-only options for every declared path; `systemctl show` alone proves configuration, not that the active process entered the new namespace. Verify startup preflight and platform readiness. A temporary-service test does not activate protection in the production gateway.

## Monitoring, approvals and closeout

Extend the existing bounded read-only monitor rather than add another repair cron. It should distinguish source-policy retirement, full source/install/manifest consistency, intentional writable proposals and native activation. Current protection in source but awaiting approval/activation is pending, not fixed. Never execute project tests/installers or repair source from a monitoring-only job.

Keep these acceptance layers separate: source guidance; local tests; independent hash-bound review; exact-head hosted CI; published complete PR and requested reviewer; approved released main; installed convergence; active native protection; observed conversational adherence. No single probe proves all layers.

Explicit scoped release authorization advances that task, but does not waive separately required GitHub approval. Do not invent approval or repeatedly ask resolved questions. A PR or source-only fix is not an activated protection. Name the real remaining blocker.

When the user says “lmk when,” notify on verified completion or a genuine blocker, not each callback. Do necessary independent work while review runs, not duplicate reviewers or redundant probes solely to fill time.

Fresh profile-scoped loading proves discovery, not compliance of a conversation already containing old instructions. File deletion does not erase earlier model context. No production health mutation or unsolicited speaker test is required for this guidance/packaging proof.

A later skill-library-only request pauses operational continuation. Save reusable procedure without continuing pending merges, installations or service operations.
