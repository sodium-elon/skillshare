# Layered CI repair and native-runtime evidence

Use for drift reconciliation when local verification, hosted checks, preview providers and running services disagree. These are reusable techniques, not a record of outstanding releases.

## 1. Inspect every hosted gate on the exact candidate head

- Read PR state/head and live check rollup. GitHub check runs and legacy commit statuses are separate surfaces; a provider such as Vercel can publish a failing commit status even when no repository workflow exists.
- Inspect both as needed:
  ```sh
  gh pr view <pr> --repo <owner/repo> --json state,headRefOid,statusCheckRollup
  gh api repos/<owner/repo>/commits/<sha>/check-runs
  gh api repos/<owner/repo>/commits/<sha>/status
  ```
- Local tests/builds and independent source review do not clear a failed hosted deployment. Preserve the failed gate and diagnose its actual error. Compare the corresponding status on current release main before claiming the failure is inherited. A successful main status is not evidence that the candidate failure is harmless.
- Keep candidate preflight output separate from settled production receipts. Mark it explicitly as not deployed. Do not promote it merely to get past an inaccessible provider diagnostic.

## 2. Refresh inherited failures without inventing a new patch

1. Inspect the PR delta and current release main. Reproduce the old failure in a disposable sibling worktree using the identified toolchain; save the exact failing identities.
2. Prove current main already contains the relevant fix and passes that narrow gate.
3. Within branch-update authorization, refresh the existing PR with an expected-head guard rather than rewriting it:
   ```sh
   gh api --method PUT repos/<owner/repo>/pulls/<pr>/update-branch \
     -f expected_head_sha=<verified-old-head>
   ```
4. Read back the new head and wait for its actual checks. Branch-update acceptance is not completion, and old green checks may refer to an earlier SHA.
5. Recheck the full matrix: repairing lint can expose previously blocked tests. Do not label the whole PR green when only the original failure is resolved. Updating a PR branch does not authorize merging its proposed dependency changes.

## 3. Recover evidence when aggregate checks confuse log retrieval

A result-publishing action can create a failing check named `Test Results` that is not an Actions job. If `gh run view --log-failed` tries to retrieve that check as a job and fails, inspect check-run metadata and annotations instead:

```sh
gh api repos/<owner/repo>/commits/<sha>/check-runs
gh api repos/<owner/repo>/check-runs/<check-id>/annotations
```

Read `output.title`, `output.summary`, `output.annotations_url`, and annotation `path`, `title`, `message`, `raw_details`. Save full evidence locally and extract failing identities/causes before dumping matrix-duplicated tracebacks. Direct job logs remain useful when available; this is a fallback strategy, not a claim that GitHub logs are generally unavailable.

## 4. Manifest/lock consistency is its own gate

A dependency bot can edit a manifest without regenerating a different package manager's lockfile. For Bun:

1. Reproduce `bun install --frozen-lockfile` in an isolated candidate with the PR's actual manifest and lock.
2. If the failure is a manifest/lock mismatch, regenerate the lock with the identified package manager. Do not edit integrity fields by hand or disable frozen installs.
3. Inspect the complete lock delta. Distinguish required transitive/optional platform entries from unrelated upgrades. A native compiler package may legitimately add platform-specific optional dependencies; confirm against its package metadata.
4. Rerun frozen installation, formatting, lint, typecheck, generated-file no-diff checks and canonical tests/coverage. Confirm production dependencies and primary checkout stayed untouched when repairing dev-only updates.
5. Freeze and independently review the final lock plus relevant manifest hashes before publishing. Passing locally with an installed package-manager version does not prove CI using `latest` behaves identically.

## 5. Repair test isolation, not legitimate production validation

Two distinct hosted failures surfaced after lint was repaired:

- Python MCP smoke tests still contacted live Google Flights despite a CI command excluding `tests/search/`; the handler returned a real external-throttle error, so success-shape assertions failed. Directory exclusion does not prove the rest of the suite is offline. Trace actual calls and use explicit transport/search fixtures for unit contract tests while retaining parameter mapping, response shape and error assertions. Keep live integration coverage explicitly identified. Do not silently skip tests or claim mocked fixtures prove current Google availability.
- JavaScript client tests observed `FLI_TIMEOUT` as the literal string `"undefined"`. Investigate setup/teardown and runtime-version differences before relaxing the production numeric parser. Restoring an originally absent environment key with `delete process.env.KEY` is portable; assigning JavaScript `undefined` can coerce it to a string. Restore originally present values exactly, preserve unrelated keys, and test both cases.

These observations establish debugging targets, not proof that a particular unpublished repair passed. Require behavioral RED where applicable, final GREEN, independent review and fresh hosted checks for the actual patch.

## 6. Match the provenance receipt to the runtime class

For interpreted/editable Python services, do not fabricate a web-build artifact:

- Verify authoritative live main, clean primary, tracked launcher, unit target, actual process cwd/cmdline and interpreter.
- Check editable-install metadata/import path resolves into the canonical checkout. A fresh interpreter import alone does not prove an older daemon loaded current code.
- When scoped activation is authorized, restart only that consumer and verify the new process.
- Hash the declared tracked library/data/manifest/launcher set against release-main Git blobs, then read back receipt hashes against disk. Separately fingerprint external unit/interpreter where useful. Explicitly exclude third-party installed dependencies, ignored bytecode and whole-process memory unless actually attested.
- Exercise a real registered MCP tool with a harmless deterministic operation. Verify the configured MCP endpoint targets this service and correlate its PID/journal response; otherwise a successful tool might have reached another deployment.
- State the exact contract proven. Airport lookup proves MCP discovery and that resolver, not external flight searches, booking or account authentication.

For HTTP services, distinguish application health, host-routed reverse-proxy health and public edge policy. An edge-generated denial to one client/user agent is not automatically an application outage. Compare local, Caddy/host-routed and public requests; inspect response source and headers, and verify normal-client/browser behavior where authorized. Record client-dependent outcomes rather than silently dropping a failing probe or declaring universal availability. Do not turn one provider's observed behavior into a permanent user-agent rule.
