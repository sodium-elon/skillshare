# Evidence-bound release progress and Python wheel isolation

## Stepwise communication

For long implementation, migration or multi-repo release tasks, acknowledge each substantive step as it begins and report its verified outcome afterward. Use a compact shape:

- **Working on:** named step and exact scope.
- **Verified:** actual result, not anticipated output.
- **Remaining / blocked:** concrete outstanding deliverable and approval/action needed.

A completion-notification request does not mean the user wants silence while work runs. Preserve progress reporting in continuation briefs. Avoid repeating a whole checkpoint after every tool result, inventing work while waiting for review, or ending with a promise that has no dispatched execution behind it.

Maintain an evidence matrix by repo and installed consumer: tested → reviewed → staged → committed → pushed → merged → installed → activated → runtime verified. These states are not interchangeable. Give exact PR links when approval is genuinely needed; unpublished work is not awaiting GitHub approval. A companion's approval does not transfer to a different head or repo. Recheck reviews, checks and merge state before acting on an approval message; synchronize primary main separately from deployment.

## Background ownership before foreground continuation

When a user resumes work that was dispatched to a scheduled job or worker, inspect fresh source/index state and existing execution ownership first. Old chat summaries may be stale: a previously failing test may now be fixed and staged by the continuation. Do not overwrite those changes or dispatch a duplicate implementation/reviewer just to fill time.

Pausing a scheduled job prevents future starts; it is not proof an already-running invocation stopped. Do not kill a shared gateway as a shortcut. Establish exclusive mutation ownership using the available supported lifecycle/status path; meanwhile perform only independent read-only work. Keep commands fail-stop so a failed prerequisite prevents commit/push. If publication succeeds but metadata readback fails, inspect the actual PR/remote state before retrying creation.

## Fresh ad-hoc verification without scratch-artifact churn

When a verification notice explicitly requests a temporary harness, use an OS-generated
`/tmp/hermes-verify-*.py` path from `tempfile.mkstemp`. Keep creation, execution and
exact-path cleanup in one bounded lifecycle when practical. Close the descriptor,
run the intended interpreter with an argument array, propagate test failures/nonzero
child exits, and unlink the exact scratch path in `finally`. This avoids leaving the
newly written verifier as another unfinished verification artifact.

Do not embed multiline Python with single-quoted strings inside a shell single-quoted
`python -c` argument: the inner quote terminates the shell argument before Python
can parse it. Prefer a short consistently quoted launcher or separate path allocation
and file writing. A quoting failure means no behavioral verification ran; fix the
launcher and execute the harness rather than reporting its intended assertions.

Separate the evidence produced by the harness:

- Executed focused regression tests are fresh changed-behavior evidence.
- Parsing JSON/Python or checking TypeScript syntax proves artifact validity only.
- Reading `all_passed` from an earlier report is historical-result inspection, not a
  fresh live probe or newly recomputed parity check.
- Report exact tests, exit status and cleanup as **ad-hoc verification**, not a fresh
  full-suite pass. A repeated explicit verification request warrants fresh execution,
  not a source edit or copied passing summary.

## Mid-run promotion and concurrent release ownership

An unexpected new commit, PR, approval or installation is a reason to refresh facts,
not to infer that a delegated reviewer violated its read-only assignment. Inspect
GitHub's actual PR/head/reviews, current index/worktree, released-main blobs and
installed hashes first; use conversation history only as secondary ownership context.
A foreground session may already be acting on newer user instructions.

If another authorized session owns deployment writes, avoid duplicate commits, PRs,
merges, installs and service restarts. Continue only independent bounded read-only
checks. Refresh the entire affected evidence vector together rather than combining
an old approval blocker with a newly installed executable. Never retry a denied
restart through another session or tool. Independently validated matching hashes
can establish that a completed review covers the current bytes; they do not identify
who wrote them or prove the already-running consumer loaded them.

## Prove the installed wheel, not an accidental source import

A wheel's successful installation does not establish that tests exercised it. Test modules may prepend `Path(__file__).parents[1] / 'src'` to `sys.path`, silently importing the working tree despite using a fresh virtualenv.

Reliable verification:

1. Freeze the intended source/test bytes and run the canonical source suite using its established interpreter.
2. Build a wheel and source distribution from that snapshot into a private scratch/output directory outside the source repo.
3. Create a fresh scratch virtualenv and install the built wheel plus declared dependencies.
4. Copy the tests into a separate scratch root that has **no project `src/` sibling**. Preserve synthetic fixtures but do not copy private exports or credentials.
5. From that scratch root, prove the package's `__file__` resolves inside the virtualenv's `site-packages`, then run discovery against the copied tests. Inspect any test-specific path overrides before trusting this proof.
6. Report source-suite and installed-wheel results separately. Rebuild after source changes; earlier wheel evidence does not cover later edits.

Missing dependencies in an unrelated system interpreter are environment evidence, not proof the candidate regressed. Do not fix a retired helper import by restoring obsolete production behavior. Adapt the obsolete test seam, preserve relevant assembly/identity/concurrency coverage, and run full discovery rather than omitting the failing module.

## Share validation across every binary intake path

A secure staging decoder does not protect a separate download/export command that independently opens a ZIP and picks its first matching member. Reuse bounded raw/ZIP payload validation across both entrypoints: single selected FIT, member/count/uncompressed-size limits before decompression, path validation, structural checks and sanitized errors. Preserve original bytes for export; use private output permissions and reject symlink targets as appropriate.

Write an actual behavioral RED for ambiguous/unsafe intake, then implement the minimal shared path. Old placeholder bytes such as a filename-shaped string are not valid FIT fixtures after structural validation: replace them with explicitly synthetic valid FIT bytes through the real parser/CRC builder, not production health exports. Test raw and ZIP paths, ambiguous members and no-write-on-failure. See the existing binary-decoder and CLI-backend migration references for detailed contracts.

## Authentication-retirement proof

A candidate that passes Personal API authentication without legacy credentials proves the candidate only. Before claiming the installed consumer is browser-free, inspect and reconcile the scoped released executable/dependencies, profile registrations, service startup dependencies, recovery wrappers and refresh/watchdog jobs. Preserve unrelated credentials, services and health history.

After authorized release/install/activation, exercise the pinned installed CLI and actual consumer read-only retrieval/staging path, with isolated credentials/cache provenance where practical. Verify expected identity/local date, lap/zone contracts, sleep wrapping and explicitly unavailable context without database mutations. Live source-label/provenance validation is distinct from matching unlabeled numerical values.

## Inventory the complete recovery surface before retirement

The migration exposed a discovery gap: the source-owned import and running-coaching
skills were updated, but an independently installed authentication-recovery skill
still recommended the retired OAuth/email-OTP flow. Find this before service removal,
not as a surprise after most activation changes have already happened.

Preflight the authorized consumer scope:

1. Identify the actual pinned executable, installed package/import path and dependency
   graph. Source, editable installs, wheels and long-lived consumers are distinct.
2. Enumerate all discoverable installed skills and their linked references, not just
   the changed repository directories. Search for the retired transport, password/
   browser/OTP instructions, token refresh and prewarming. Judge context: an explicit
   prohibition is not a stale executable recommendation.
3. Inventory profile MCP registrations, exact scheduled-job names and IDs, wrapper
   scripts, unit dependencies and the service manager that actually owns each unit.
   `systemctl` and `systemctl --user` inspect different namespaces; system-level
   not-found does not establish that the user service is absent or stopped.
4. Classify ownership of every remaining active guide/helper. Preserve useful knowledge
   and private data; repair source-owned guidance through its canonical reviewed
   release rather than silently overwriting installed-only knowledge. Archive obsolete
   wrappers outside active discovery only within authorized cleanup scope.
5. Inspect build-output settings before the production build. A package script's
   dotenv-loaded output path may target live `srv` even when the repository's default
   output directory is separate. Preserve the previous output or use the supported
   staging mechanism before an in-place build; do not infer a safe destination from
   symlink checks alone.
6. Plan restart authorization and final read-only consumer proof before applying
   configuration/service changes. Stage source/install, activation and verification
   as separately observable phases, with a truthful incomplete state if blocked.

## Approval-blocked activation is not completed retirement

An approved GitHub revision and broad user instruction to proceed do not override a
subsequent tool-level service-control approval timeout. After such a block:

- Respect its precise pause scope; do not retry the restart with systemctl, hidden
  subprocesses, renamed scripts or another tool. Do not continue further cleanup
  side effects if the response pauses the workflow.
- Report separately what was merged, installed, removed, stopped and actually
  restarted, using observed outputs. Do not imply earlier successful steps rolled
  back just because a later restart was blocked.
- Name the exact blocked profile/command and the remaining cleanup items. A running
  pre-change gateway may retain the old MCP toolset even after on-disk registration
  removal; a fresh CLI process cannot prove the old process reloaded it.
- Obtain scoped renewed approval through the supported path. On resumption, refresh
  unit PID/start time, profile registration, skill hashes and job state before acting;
  an external restart may already have resolved part of the blocker.
- Finish with read-only authenticated proof from the installed executable and actual
  consumer, and distinguish readiness, loaded capability registration, exercised
  policy and business-data retrieval. Do not use health-record imports as a smoke test.

On a model-switch complaint, distinguish configured primary/fallback from actual per-request execution. Configuration alone does not prove fallback ran, its cause, or who selected it. Correlate runtime evidence before attribution; do not silently change selection to make the task finish.
