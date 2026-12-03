# Dependency maintenance: landing safety, test fixtures, and evidence contracts

Use with the fleet-maintenance and gate-integrity references. These are reusable verification patterns, not standing authorization for production changes or permanent package holds.

## Separate source quality from landing authorization

Inspect push effects before investing in migrations: workflows, repository rules, hooks when visible, hosting/deployment history, and release/version automation. Classify the trigger and effect separately:

- A main-push container publication or production hosting integration can make a normal source push exceed a source-only maintenance authorization.
- Tag-only artifact uploads are not equivalent to main-push publication; inspect conditions rather than blocking every workflow containing an upload step.
- An automatic formatting workflow can create and auto-merge a second, unversioned commit/PR. Even without deployment, this can conflict with a same-change SemVer policy. Preserve the existing workflow and request the necessary owner reconciliation unless changing that automation is explicitly authorized.
- Dirty instruction files are an ownership/reconciliation task, not evidence of an unsafe deployment trigger.
- An inaccessible hook/settings endpoint means unknown visibility, not proof of an integration and not proof of its absence. Record the HTTP result and the precise owner verification needed.

A static review can approve an exact source snapshot while expressly prohibiting landing. Preserve separate fields for source findings, landing findings, and authorization. Never reduce this to a bare `passed: true`. Read every blocking finding and the review's stated scope before committing or pushing.

When landing is genuinely held, preserve the candidate and its receipts. Do not change release automation merely to remove the hold, claim the candidate merged, or repeatedly rebuild it without a new purpose.

## Repair test dependencies without inventing application behavior

A clean isolated install is valuable precisely because it exposes undeclared test tooling. Inspect imports and project extras/build declarations, then add the missing *test* dependencies to the existing dev extra rather than installing them globally or adding optional device engines to production dependencies.

Use an exported authoritative-base tree in disposable storage for an honest baseline comparison. Run it under the same controlled interpreter/dependency environment, make sure imports select baseline source rather than an editable candidate, and record any differences from the original fresh-install environment. A baseline failure explains provenance; it does not authorize landing a failing candidate.

For necessary fixture repairs:

- Replace frozen release-number assertions with comparisons to canonical release metadata. Keep assertions that all shipped release surfaces agree.
- When tests patch an obsolete API seam, inspect the actual call chain and patch the current published/implemented seam. Retain the behavioral assertion (for example, an exact unavailable result and no dispatch); do not modify product behavior merely to satisfy an obsolete mock.
- If a wrapper test already replaces model/audio implementations with fakes, inject those specific fake modules before import instead of requiring hardware drivers or model downloads just to replace them. Preserve or strengthen the wrapper assertions. This does not validate the real device SDK; report that boundary explicitly.
- Do not fabricate responses or claim a live service roundtrip from mocked unit tests.

## Portable tests and separately exercised host integration

Tests must not hard-code an installed agent checkout/profile path or borrow its writable environment. A host integration should accept a source fixture through ordinary test import configuration, such as an explicitly supplied `PYTHONPATH`, and create state only in temporary test storage.

Where an integration is genuinely optional in standalone CI, a precise `pytest.importorskip` with a documented reason can express that boundary. It is NOT permission to skip a required gate or conceal a migration failure. Run and record a separate real-source integration gate when the source fixture is available. For high-assurance maintenance, run the whole suite with that fixture as well, so the host test actually executes rather than merely passing through a skip. Report portable and integrated pass/skip counts separately.

Keep the source fixture read-only and hide real profiles/credentials. Do not expose the installed gateway, tokens, speakers, production database, or actual runtime to satisfy imports. Temporary test databases remain subject to the current request's explicit database authorization; this recipe is not blanket permission to create them.

## Offline PEP 517 builds without weakening build checks

An offline test can invoke `python -m build` internally, whose isolated build environment still needs declared build-system packages. Do not enable egress for the full test suite or silently remove build isolation.

1. Inspect `[build-system]` and permitted build hooks.
2. In the credential-free prerequisite-provisioning phase, download the declared build requirements and their dependencies into an ignored, candidate-local wheelhouse, using the project's registry/policy.
3. Run the unchanged build/test commands without network access, supplying `PIP_NO_INDEX=1` and `PIP_FIND_LINKS=<wheelhouse>` to subprocesses too.
4. Exercise supported interpreter versions where declared CI matrices matter; one interpreter can resolve a different compatible dependency release than another.
5. Validate the resulting wheel/sdist with the project's release-integrity gate. Keep artifacts isolated and uncommitted; building is not publication or runtime installation.

Record the actual interpreter, resolved packages, command, environment boundary, exit status, and log hash. Do not immortalize a particular missing binary or package wheel availability as a permanent tool limitation.

## Receipts have schemas; filenames are not evidence

Before generating review/landing summaries, inspect the actual receipt writer or existing receipt structure. Do not guess `.json` versus `.result.json`, schema filenames, field names, or landing artifact names from memory. A missing expected file is not proof the operation failed or succeeded: locate the real receipt and verify it.

Maintain an explicit artifact index containing paths and schema/version where useful. Before closeout:

- Verify each recorded log's hash against its real bytes.
- Verify the final changed-file path set and hashes, not just a historical gate list.
- Bind independent review to those exact final hashes; source edits invalidate that binding.
- Recheck authoritative main and release version before landing, and read back the exact remote commit and blobs after pushing.
- Separately record primary reconciliation, preserved owned instructions/unrelated work, remote bot configuration/security-setting verification, and production activation status.
- Read exact-head hosted checks after pushing. A local pass or an `in_progress` check is not hosted CI success. When applicable, use a bounded `gh run watch <run-id> --repo <owner/repo> --exit-status`, then independently read back the completed check against the landed SHA. Preserve the watch exit code/log and distinguish deprecation annotations from failing gates.
- Security-alert counts need endpoint and graph-completeness qualifiers. Count accessible alert records, not presumed unique vulnerable packages; inaccessible/disabled endpoints are UNKNOWN, not zero. Consult current official ecosystem documentation and inspect actual lock format for dependency-graph limitations. Enabled settings plus remote bot YAML do not establish complete graph ingestion or vulnerability-free source/runtime. A narrow tested source update must not be reported as resolving unrelated existing alerts.
- Finish an authorized landing transaction through remote SHA/version verification, primary fast-forward, owned-byte preservation and cleanup of only the proven landed clean candidate. Save a dated final receipt as well as the mutable latest receipt, and verify referenced logs/hashes before releasing the run lock.
- If interrupted before review or push, label the candidate prepared/unlanded and retain its remaining steps. Writing a landing script is not landing.

Reserve the final transaction budget before expanding into another project. Finish a small eligible candidate's review, push/read-back, reconciliation, receipt and safe cleanup before starting another migration. Registry coverage, bot coverage, source landing, hosted checks and runtime activation are distinct completion dimensions.
