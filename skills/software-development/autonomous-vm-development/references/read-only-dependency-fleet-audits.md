# Read-only dependency fleet and bot-PR audits

Use for independent verification alongside a parent maintenance run. Registry reports are inputs, not proof of completeness. Keep dated findings in reports, not this skill.

## Scope and evidence

1. Honor the requested read-only boundary: GET API requests and read-only Git/filesystem discovery; write only audit artifacts/support scripts. No fetch/checkout, source edits, comments/reviews, settings changes, merge, publishing, deployment or restart. Parent owns source mutations. Record authorization; patch/minor approval never implies majors or deployment.
2. For a specified account, capture `gh auth token --user ACCOUNT` in memory, put it in a copied subprocess environment as `GH_TOKEN`, remove conflicting `GITHUB_TOKEN`, and verify GET `/user`. Never print/store the token or switch shared auth state. Use that environment for every API subprocess.
3. Enforce one global concurrency ceiling (three when requested), without nested request pools. Record endpoint, method, HTTP status, UTC fetch time, request ID, pagination completeness, commit SHA and evidence source. Hash source reports at start and finish because the parent may update them concurrently.
4. Discover canonical primary roots independently from workspace wrappers; distinguish `.git` directories from linked-worktree `.git` files and exclude operational/runtime copies. Enumerate manifests from untruncated trees pinned to resolved remote default-branch SHAs. Compare against both included and explicitly excluded manifests. Deliberately excluded examples are not unexplained omissions. npm scanning does not cover Python, Cargo, Actions or all transitives. Operational `setup.py` filename matches are candidates, not proven package roots.

## Bot-PR verification

- Freshly list every open PR with complete pagination, not just entries in a prior report. Separate manual PRs from bot PRs; manual PRs remain outside bot-only authorization.
- Record author login, stable ID, REST type, commit authors and signature verification. Verified Dependabot commits strengthen attribution; do not claim installed-app identity/permissions when not exposed.
- Pin the PR head SHA. Read that SHA's checks, latest status per context, combined status and workflow runs. No exact-head checks means missing evidence, not success. Superseded historical failed statuses are not current failures. Re-read PR metadata to detect a changed head. Any later bump/rebase invalidates the CI receipt.
- Inspect every complete diff, not filenames alone. Manifests may change scripts/lifecycle hooks. Action-only workflow updates should change dependency references, not executable job behavior. Missing/truncated patches require fuller blob/diff evidence; mark unknown rather than verified.
- Classify each requested dependency transition, including grouped PRs, from exact manifest/lock patches corroborated by the bot body. Distinguish declared-range changes from resolved-version changes and incidental lock metadata. Titles alone cannot settle grouped updates. Mixed groups inherit their highest-risk update.
- Check same-PR app/release version-bump policy against current authoritative main. Missing bumps are parent-owned follow-up, not permission for an auditor to edit. For Python-only updates in mixed repos, resolve release scope instead of blindly bumping unrelated JS apps. Recheck CI after parent amendments.

## Identity, protections, coverage, and side-effect evidence

- Separate official bot-user matching from PR app attribution. GET `/users/dependabot%5Bbot%5D` and `/apps/dependabot` can establish current official user/app IDs; compare each PR's stable author ID and type. A null `performed_via_github_app` is not a non-null attribution and says nothing about installation permissions. Preserve that distinction explicitly.
- Query `/branches/{branch}`, `/branches/{branch}/protection`, `/rules/branches/{branch}`, and `/rulesets?includes_parents=true` independently. Preserve affirmative `protected: false` evidence alongside endpoint-specific UNKNOWNs, rather than turning a settings 403/404 into either no protection or a fleet-wide hold. When available, record required review count, stale-review dismissal, latest-push approval, strict required check names/app IDs, ruleset enforcement and bypass actors. Admin permission or `enforce_admins: false` never authorizes a requested no-bypass audit to bypass reviews.
- Read `/actions/workflows` registration/state separately from committed YAML and repository Actions enablement. All can be active while a PR head has no check runs. Infrastructure/update jobs are not application tests; skipped/neutral checks do not alone prove applicable application CI ran. A repo with no application workflow/checks is a conditional verification case, not a green CI result.
- Inspect bot coverage beyond npm: Python pip/uv, Cargo, Actions, nested manifests, and inline pinned dependencies in CI. A scheduled `github-actions` entry does not cover native Cargo or Python source packages. `open-pull-requests-limit: 0` disables scheduled version-update PRs for that entry, not independently enabled security updates. Existing security PRs are not proof that routine source-version coverage exists. Committed configuration is not proof of successful bot runs.
- Main-push effects include automatic branch pushes, PR creation/update, and auto-merge attempts, not just deployment. Inspect autofix workflows, path filters, reusable callers, token requirements and has-fixes guards. Match each PR's changed paths against those filters; a nested lock update does not automatically match a root-only lock path. Mark conditional behavior rather than claiming the secret exists or the side effect already happened.
- Strengthen deployment evidence with exact main SHA, matching Production deployment/status and bot identity; strengthen publishing evidence with a main-push run and successful publish job/step. Repository guards may exempt a fork even when workflow names imply deployment. Keep release/tag/manual-only effects separate from bare-main-push effects.

## Dependabot alert pagination

The alerts endpoint uses cursor pagination. Follow the actual `Link` header's `rel="next"` URL; do not synthesize `page=2`. Numeric-page requests may return HTTP 400. Generic page-number helpers for PR files/checks must not be reused blindly.

Retain fetched items if a later page fails. Emit `complete: false`, HTTP evidence and a lower-bound count; never report failure/empty results as zero alerts. Assert full pagination before claiming totals. Do not broaden credential scopes to solve an unsupported pagination parameter, even if CLI diagnostics suggest a scope refresh.

## Deployment and security interpretation

- Read workflow triggers, path/branch/tag filters, reusable-workflow callers, job conditions and repository guards. A Deploy workflow is not proof this fork deploys; upstream-only repository guards can make jobs inapplicable. Main-push image publication with `push: true` is a real side effect and holds landing when publication is unauthorized.
- Successful external Production deployments plus hosting configuration warrant a conservative hold until the owner resolves Git integration. Label inference separately from proven trigger. Absence of deploy workflows/hooks does not prove external apps are absent.
- Push permission is not admin permission. Settings HTTP 404 can mean inaccessible or disabled; only an explicit successful response such as `enabled: false` proves disabled. Alert HTTP 403 means unreadable, not zero.
- SBOM success or zero alerts does not establish graph completeness. For multiple-document pnpm YAML locks, preserve pinned-file evidence and consult current official GitHub support documentation. Do not downgrade manager/lock format to hide a graph limitation.

## Report validation

JSON needs a small summary plus per-repo/PR evidence, blockers, limitations and validation. Separate prior-report evidence from fresh requests. Validate expected fleet count, discovered roots, all open bot PRs, pagination, untruncated trees, stable PR heads, classifications, source-report changes and merge eligibility. Keep generation resumable and helpers import-safe: avoid executing snippets from a larger script that accidentally omit constants or trigger its runner. Do not persist dated counts or hold decisions as reusable policy.
