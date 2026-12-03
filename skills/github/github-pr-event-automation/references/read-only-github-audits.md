# Read-only GitHub bot, security, and landing-safety audits

## Scope and identity

1. Read the supplied registry; use its canonical repository field rather than guessing from local directories/remotes. Include non-npm projects when bot/security auditing applies. Distinguish retired, archived, upstream, and non-repository wrappers. Retirement can be explicit policy even when GitHub `archived=false`.
2. Prior scripts are implementation references, never evidence of current state. Write only authorized report artifacts; do not edit repositories, profiles, skills, or services during an audit unless independently authorized.
3. For an account-pinned audit, remove inherited `GH_TOKEN`, `GITHUB_TOKEN`, and enterprise token overrides from the credential-selection subprocess environment; retrieve `gh auth token --hostname github.com --user <requested-login>`. Keep the token in memory, never command output or files. Verify authenticated GET `/user` before collecting evidence. Do not globally switch accounts or substitute an admin token when reads fail.
4. Enforce HTTP GET only. No enabling settings, pushes, dispatches, reruns, redeliveries, approvals, merges, or runtime activation. Published workflow commands are evidence to read, not commands to execute.

## Bounded collection

Use one executor of at most the requested concurrency (three was proven sufficient), with sequential requests inside each repository worker, or a single shared HTTP semaphore. Never multiply repository concurrency by per-repository concurrency. Count docs requests against the same global budget, or fetch docs outside the worker phase. Bound timeouts, total deadline, page count, file sizes, and historical samples; record those limits.

Resolve fresh repository metadata, default branch, and exact commit SHA. Pin recursive tree and file contents to that SHA, record tree truncation, blob SHA, content SHA-256, timestamp, and HTTP request ID. Re-read the branch at the end and flag head movement. Do not silently combine evidence from different default-branch commits.

Collect under `repos/OWNER/REPO/`:

- Metadata, branch protection, and applicable rulesets.
- `vulnerability-alerts` and `automated-security-fixes`.
- `dependabot/alerts?state=open&per_page=100` and `pulls?state=open&per_page=100`, following Link `rel=next` to exhaustion or a declared bound. Filter all retrieved PR pages for Dependabot/Renovate authors. Pagination completeness is separate from retrieved item count.
- `hooks`, `environments`, and `actions/workflows` (paginate list responses).
- Recent bounded `actions/runs` and `deployments`; statuses for each sampled deployment, preferably paginated with a declared bound.
- Exact-head combined status, individual statuses, and check runs. A successful old-head check does not validate a proposed update. Failed Dependabot checks with null output establish failure, not its cause.
- Remote bot configuration files, workflow source, deployment configuration, and lock/manifests needed to explain ecosystem coverage.
- `dependency-graph/sbom` where readable; record ecosystem counts, graph timestamp, and coverage caveat rather than claiming a complete vulnerability scan.

## Interpreting access and redaction

- Alert setting GET 204 means enabled. GET 404 means disabled **or inaccessible**; inspect permissions but do not collapse uncertainty.
- Automated-security-fixes GET 200 exposes `enabled` and `paused`; preserve both. An enabled-but-paused updater is not running normally.
- Alert GET 403/404 is **unknown**, not zero alerts. Store HTTP status, error, completeness=false, and retrieved-item count separately. Do not let an empty fallback list become a clean-security claim.
- An SBOM proves some graph extraction only. Repository-only SBOMs or unexpectedly sparse ecosystem packages merit explicit coverage caveats. A nonempty graph can include stale or partial evidence.
- Save webhook ID, active flag, events, destination hostname, and last response code/status. Omit config secrets and full payload URL paths/query strings. Redact credential-bearing external URLs throughout stored workflow/config/error evidence too; never dump raw hook responses. Keep hashes of original file bytes distinct from redacted content.
- No visible hooks, workflows, or deployments is not proof of no external GitHub App/hosting integration. Inaccessible hooks must be distinguished from a successful empty hook list.

## Production and bot side effects

Read workflow bodies and job/step guards, not filenames alone. Trace reusable workflows and branch/path/tag/release/manual conditions. Record permissions, deployment environments, approval rules, publish commands, and automation capable of committing/pushing or auto-merging.

Proven patterns to check without assuming today's repository state:

- A main-push Docker workflow with `push: true` publishes images even if the deployment API is empty.
- Vercel Production history establishes an integration despite zero workflow files. Environment name `Production` may coexist with `production_environment=false`; inspect both plus deployment statuses.
- Upstream-repository guards can disable Pages/container jobs in a personal repository while adjacent jobs remain unguarded. Check each job.
- JS autofix workflows can push branches and request PR auto-merge via PAT. This is a landing side effect even without production publication.
- A release-on-main workflow may create another version commit, tag, and GitHub Release. Reconcile with same-PR version policy; retired repos must not be revived.
- Changesets configured only with a version command opens a version PR; do not invent npm publication. Still flag conflicts with applicable same-PR SemVer policy.
- Separate routine version-update coverage from security-update settings. Missing ecosystem entries do not prove security updates are disabled.

Use conclusions such as HOLD_AUTOPUBLISH, EXCLUDED_RETIRED, CONDITIONAL_AUTOMATION, UNKNOWN_EXTERNAL_INTEGRATION, and REVIEW_ONLY_NO_VISIBLE_PRODUCTION_TRIGGER. Include reasons and evidence paths. None authorizes a merge or deployment.

## Official Dependabot research (re-fetch for each audit)

Authoritative pages:

- https://docs.github.com/en/code-security/reference/supply-chain-security/supported-ecosystems-and-repositories
- https://docs.github.com/en/code-security/reference/supply-chain-security/dependabot-options-reference

Verified on 2026-11-30, not a permanent support promise:

- pnpm 7–12 uses ecosystem `npm` for version updates. When pnpm writes two YAML documents in `pnpm-lock.yaml` (default for pnpm12 projects pinning the manager), the dependency graph does not detect those lockfile dependencies. Version updates can work while alerts/security-update PRs are absent and existing alerts can close. Inspect actual remote lockfile document separators; do not infer coverage just from a version string or SBOM count.
- Native `uv` ecosystem was listed as `uv`, supported version v0.11, with version and security updates supported. A `pip` entry is not evidence of native uv-lock maintenance. Likewise, match Bun locks against current native Bun support rather than treating `npm` as universal.
- `open-pull-requests-limit: 0` disables routine version PRs only. Security PRs use a separate fixed limit of 10; settings and graph coverage still matter. Existing security PRs under limit0 are expected, not contradictory.

Store fetched/resolved URL, timestamp, source hash, and short relevant excerpts. HTML tables often encode Supported/Not supported in SVG `aria-label` rather than visible text; preserve those labels when extracting table rows. Strip script payloads to avoid duplicated hydration content and use short targeted excerpts rather than giant page dumps.

## Artifact verification

Compact JSON should contain identity, read-only method, registry hash, scope/exclusions, request limits, docs evidence, per-repo pinned SHA, evidence, unknowns, bot gaps, and landing decision. Summary text should be independently readable. Validate repository coverage matches registry, pagination flags are accurate, known alert totals exclude inaccessible repos, bot PR pagination is complete or flagged, and secrets/full webhook URLs are absent. For concise Telegram delivery, group repositories by conclusion and return exact JSON/summary paths; leave detailed evidence in files.
