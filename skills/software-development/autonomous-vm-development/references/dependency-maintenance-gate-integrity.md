# Dependency-maintenance gate integrity and bounded closeout

These are reusable lessons from a fleet-maintenance run that exhausted its tool budget before landing. Observed package versions are examples, not permanent pins or exclusions.

## Prove the gate checks real source

A TypeScript solution config can contain `files: []` and `references`. Running `tsc -p . --noEmit` against that root may return success without checking referenced applications. Inspect the actual tsconfigs before trusting a named `typecheck` script. Run the full build as an independent gate; where appropriate, repair the canonical typecheck to use build mode (`tsc -b`) rather than merely adding an extra ad-hoc check.

Use a behavioral regression, not an assertion that a script contains a particular string:

1. Make a temporary fixture with an empty root and a referenced child project.
2. Put `export const label: string = 42` in the child.
3. Execute the project's declared compiler command with the installed compiler, in that fixture, with a timeout. Assert failure contains the expected type diagnostic.
4. Replace the value with a string and assert success.
5. Delete only the fixture in `finally`.

This caught a real false-green dashboard typecheck. A passing lint/test command is not proof that production build APIs or project references compile.

## Preserve manager policy across sandbox boundaries

For pnpm versions supporting `verifyDepsBeforeRun`, `run`/`exec` may automatically reinstall when the invocation's settings differ from those recorded by installation. This can mutate `node_modules` and stall a network-isolated hook even after a frozen install passed.

- First obtain a tight diagnostic by invoking the **declared manager version** with `--config.verifyDepsBeforeRun=error`. This fails instead of auto-installing; it does not disable the dependency check.
- Compare the reported setting with the successful install command. In the observed case, the install used `--config.minimumReleaseAgeStrict=true` but the hook invocation did not.
- Pass that same strict setting explicitly to the hook's manager invocation. Verify with a bounded hook run before committing/pushing.
- A private, ignored PATH shim can invoke the real pinned manager with those exact options. It must forward arguments unchanged, retain the actual hooks/checks, and never become a shared/global manager replacement. Do not use `verifyDepsBeforeRun=false` or disable hooks to conceal the mismatch.
- Do not assume environment-variable spellings are honored by every manager implementation; verify the resolved behavior with actual CLI output.
- After a timed-out auto-install, verify installation consistency before reusing the dependency tree.

Read the current pnpm settings documentation before applying version-sensitive options. Newly published updates rejected by the unchanged release-age policy are legitimate time-bounded holds. Record publication time, actual resolver rejection and next revisit condition; do not add automatic age exemptions.

## Keep raw registry proposals separate from policy-aware ncu results

A global `--target latest` can override a repository's `.ncurc` per-package target function. Copying that configuration into a registry snapshot is not proof its targets were honored.

- Run the repository-policy-aware check without a conflicting CLI target override. Preserve its exact command, tool version, exit code and parsed proposals.
- If a separate raw-latest inventory is useful, label it explicitly and retain both outputs. Do not silently substitute raw proposals for the policy-aware update set.
- Independently query current releases, publication timestamps and peers for rejected/target-held packages. An ncu exclusion is not proof that the old compatibility rationale still holds.
- Select the highest verified policy-eligible stable version, not necessarily the raw latest: an intermediate patch may have matured while a newer patch remains inside the release-age window. Record raw proposal, selected version, actual applied version and revisit condition separately.
- Derive fleet totals from the manifest inventory, rather than counting mentally or copying yesterday's totals. Distinguish eligible checked manifests, retired exclusions, repositories, package-manager roots and operational wrappers.

## Sandbox credentials and mount prerequisites explicitly

An allowlisted environment and disposable `HOME` do not prevent project code from opening absolute credential paths. Supplement hidden actual Hermes/profile and wrapper env directories with masks for real GitHub CLI configuration, SSH material, npm credentials and Git credential files, where present. Use empty tmpfs directories or read-only `/dev/null` file binds; never print credential contents while discovering configuration. Supply scoped push authentication only to the Git transaction, and hide it from project hooks/test subprocesses.

Bind-mount sources must exist before sandbox startup. A test-fixture venv that will be created by the command cannot also be an unconditional prerequisite mount for that command. Separate provisioning from integration execution, and expose an optional read-only fixture mount only after checking that its source exists. Preserve the failed startup receipt, retry the same intended command after correcting the harness boundary, and exercise an absent-fixture regression in disposable storage. This is a general prerequisite-ordering rule, not a permanent claim that a tool or interpreter is unavailable.

If the sandbox boundary is strengthened after an initial successful run, rerun the complete applicable gates under the stronger boundary with new immutable attempt names. Keep the final gate index pointing to those real results; unchanged source hashes can remain review-bound, but do not claim that earlier execution used protections added later.

## Distinguish workspace membership from ancestor lockfiles

An ancestor `package-lock.json` does not automatically own every nested manifest. Compare the root workspace patterns with each nested package. Independently managed documentation sites, bridges and sidecars may own separate locks and need separate resolution, frozen installation and gates. Updating all manifests while regenerating only the root lock leaves an incomplete candidate.

## Verify the final dependency graph, not only strict resolution

A strict npm install can succeed while compatible ranges retain multiple context-bearing runtime versions. An assistant-ui update, for example, left two React/core/store/tap clusters and caused provider-context failures.

1. Inspect `npm ls <cluster packages> --all` and the corresponding lock records.
2. Verify the packages' published ranges really permit a common current version.
3. Try a policy-preserving `npm dedupe --ignore-scripts --strict-peer-deps` where appropriate.
4. Run the exact failing provider/runtime regression, then full gates.

Do not replace this diagnosis with peer overrides or arbitrary rollbacks. Preserve lockfile graph invariants in regression coverage when package identity matters.

## API migrations must preserve the application's contract

Successful module resolution does not prove component/API compatibility. A UI library may retain component names while removing presentation props, font assets or destructive-state styling.

- Inspect the installed published declarations and implementation before changing callers.
- For a widely used old dashboard/plugin contract, a small typed compatibility boundary may be narrower and safer than hundreds of unrelated JSX edits. Translate removed props into supported APIs; consume obsolete flags rather than leaking them into HTML. Preserve labels, disabled states, semantic heading elements, compact sizing and destructive/status colors.
- Add RED/GREEN tests using actual rendered output, not only string checks on imports. Exercise confirmation behavior separately; changing a confirmation component is not a cosmetic import repair.
- Check packaged assets and build warnings. An unresolved font URL is not verified functionality just because bundling exits zero. Determine asset ownership/licensing or record the unresolved migration; never invent or redistribute a font without establishing permission.
- Electron runtime updates can also require matching `build.electronVersion`, named import migrations, and asynchronous clipboard read/write handling. Test completion ordering and rejected writes using injected boundaries; never touch the live system clipboard in tests.

## Native prerequisites without application-test egress

A sandboxed build can require official Electron headers/binaries or a native rebuild. Inspect the exact download/build scripts first. If authorized, provision only those prerequisites in a credential-free sandbox with candidate-local persistent HOME/cache and tightly scoped network access. Then rerun canonical application gates with egress disabled and real profiles hidden. Do not enable network for the entire test suite or bind the installed runtime writable merely to satisfy a cache miss.

A compiler downgrade is not automatically a repair. In the observed Docusaurus migration, TypeScript 7 rejected inherited `baseUrl`, while TypeScript 6 also failed on its deprecation. Neither was a verified green selection. Diagnose inherited configuration and retest; do not memorialize the intermediate downgrade as a working compatibility hold.

## Budget, evidence and lock lifetime are correctness concerns

- Check fleet registry coverage first, then write sequentially. **Close out a small verified project before expanding into a large multi-surface candidate.** Reserve enough calls for independent review, final hashes, remote recheck, landing/read-back, lossless primary reconciliation and lock release.
- Dispatch independent review promptly once a snapshot is frozen, and continue other independent work. Do not poll delegations or treat an unreturned review as approval. New source/config changes invalidate a previous snapshot review.
- Use immutable attempt-specific log paths. Reusing a filename overwrites earlier evidence and invalidates recorded hashes. Store compact summaries in the latest report and reference full logs externally.
- Record selected dependency deltas, explicit holds, actual gate results, remaining deliverables and whether the final candidate—not an intermediate one—was verified. Never summarize `registry_checked` as completed fleet maintenance.
- Tie the nonblocking flock descriptor to the actual controller's lifetime, with `finally` cleanup. Avoid a detached long-sleep lock holder that survives an interrupted agent. If a tracked holder is unavoidable, retain its handle, release it during closeout, and report a failure to release honestly.
- Bounded commands must bound descendants too. Sandbox helpers can create process/session boundaries; use an appropriate PID-namespace/process-tree lifecycle, and verify that timed-out owned children exited before reinstalling. Never kill unrelated processes by executable name.
- On interruption, preserve useful candidates and report exactly what remains. Do not claim commits, review, deployment, or runtime activation that did not occur.
