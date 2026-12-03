# Staged web-release convergence

Use for authorized convergence of a bounded set of workspace web apps: clean authoritative source → real build → scoped activation → canonical receipt → live proof. This complements `provenance-release-closeout.md`.

## Authorization and bounded execution

- Enumerate the approved projects, source authorities, canonical deployment commands and relevant units before mutation. Preserve unrelated worktrees and operational data.
- Distinguish an actual unsatisfied source-review/human/protection gate from an agent's assumption. Cite its governing instruction or current GitHub evidence. A protection API 404 alone proves neither protection nor its absence. Do not invent a fresh approval requirement for already-authorized current-main activation; equally, activation permission does not waive an established gate for new source changes.
- Before launching optional reviews or broad checks, reserve capacity for canonical receipts and report closeout. Avoid spending the entire execution budget collecting evidence that never reaches the delivered report.

## Isolated production builds

1. Capture current main/remote identity, clean status, tracked build-input hashes, live output inventory, original receipt and process identity before building. Recheck source identity after the build.
2. Select a unique wrapper-level stage. Inspect the actual configuration and environment-loading order; do not assume an inherited variable wins.
3. For the inspected Nitro configuration, account for BOTH `NITRO_OUTPUTDIR` (native Nitro override) and `NITRO_OUTPUT_DIR` (project config variable). When both are supported, pin both to the same private `.output` directory. A legacy-only override can leave a native inherited value pointing at live output. Verify the emitted path in build output and inventory.
4. For Astro scripts that source a production profile and overwrite `SRV_DIR`, use and verify an explicit supported CLI override such as `pnpm build --outDir <absolute-stage>/srv`. Changing the outer shell's `SRV_DIR` alone is not staging proof.
5. For Vite static apps, an inspected `BUILD_OUT_DIR=<absolute-stage>/srv pnpm build` configuration can isolate output. Confirm the effective output path, not merely exit zero.
6. Validate entrypoints, full emitted-file inventory and symlinks before promotion. Preserve links when copying. Retain the old output, launcher and receipt outside disposable staging; verify backup hashes before activation. A rollback copy deleted by successful cleanup is not a durable operator backup.
7. Use the project's canonical deployment command where required. Do not route around it with hidden command shims or claim a staged build alone deployed the service. If that command is unsafe, repair and test its owned source through the applicable source gate.

## Deployment regression fixtures

Use disposable directories and fake builder/service commands; never reproduce destructive failures against production. Cover:
- build failure retains every old runtime byte and performs no service action;
- missing/empty entrypoint prevents promotion;
- valid output is promoted before exactly one scoped app restart;
- restart failure restores prior output;
- inherited native output overrides cannot redirect the build over live output.

Make the fake builder honor the same output-variable precedence as the real builder. A fixture that recognizes only the legacy variable cannot catch the native-override defect. Run the tests against a temporary unchanged-baseline manifest to establish RED without resetting a shared checkout.

## Review and test harnesses

- Format before freezing the reviewed snapshot. Formatting a reviewed file changes its hash and requires renewed review of that file.
- A reviewer must be able to create disposable fixtures. If a read-only sandbox prevents `/tmp` setup, retain that failed harness evidence and rerun with a writable scratch cwd while keeping candidate source outside its write scope. Do not label setup failure a source regression or claim the independent tests passed.
- Keep review findings conditional when appropriate: an independently verified external durable backup can satisfy an operator-backup prerequisite without adding unnecessary application code. Recheck the reviewed hashes and the exact backup condition.
- If canonical browser tests require a different Playwright revision, install the project's matching browser into a private operational cache using `PLAYWRIGHT_BROWSERS_PATH=<cache> pnpm exec playwright install chromium`, then rerun the entire canonical suite with that same cache. Do not substitute an unrelated browser or omit Storybook tests.
- Where repository policy requires offline tests, a working Linux user/network namespace recipe is `unshare --user --map-root-user --net bash -c 'ip link set lo up && PLAYWRIGHT_BROWSERS_PATH=<cache> CI=true pnpm test'`. Check namespace capability rather than assuming it exists.

## Live proof and report integrity

- Bind each activation to the fresh build, complete emitted inventory, actual unit/MainPID/cwd/argv/executable and a successful direct upstream request.
- Check upstream, local proxy and configured public edge separately. Fetch at least one actual emitted immutable asset over every working route and compare its response SHA256 with the built file. SSR HTML may contain per-request differences, so unequal whole-page hashes alone are not drift.
- A new scoped app unit is separate from changing proxy/global infrastructure. Record its installed target, enablement and exact executable/dependency paths. Keep unconfigured public URLs explicitly N/A.
- Declare external runtime dependency and process-memory limits; an emitted bundle hash map is not an attestation of arbitrary external `node_modules` or heap bytes.
- Update each canonical wrapper receipt atomically after its project succeeds. Archive original receipts and retain rollback paths. Do not restamp an unchanged/unknown older runtime as a new release.
- Persist an incremental aggregate report after every substantive result, including late tests, backup verification and reviewer outcomes. Before final response, reread and validate the saved report against final receipts and process observations. The delivered report must not lag behind claims in the final answer.
- If execution is interrupted, name exactly what remains unrecorded or pending. A candidate with passing tests but no commit/PR is not a published human-approval handoff; report that distinction and do not invent a PR URL.
