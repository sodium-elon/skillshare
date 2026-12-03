# Packed-runtime release gates and fail-stop closeout

Use for compiled-service drift repair, especially when source tests pass but a clean output must run independently of the checkout.

## Verify the output before activating it

A successful build and a harmless SSR route are necessary but insufficient. Inventory external package imports in the emitted server and prove their resolution/import from the OUTPUT location, not the development cwd. Keep this inert: importing a driver is not permission to construct a client, connect to a database, authenticate, fetch activities, or perform a write.

For an ESM server with an external driver:

```js
import assert from 'node:assert/strict'
import { createRequire } from 'node:module'
import { resolve } from 'node:path'
import { pathToFileURL } from 'node:url'

const output = resolve(process.argv[2])
const require = createRequire(resolve(output, 'server/index.mjs'))
const { default: postgres } = await import(pathToFileURL(require.resolve('postgres')).href)
assert.equal(typeof postgres, 'function')
// Do NOT call postgres(): this probe establishes packaging, not DB availability.
```

`require('postgres')` may return an ESM namespace rather than a callable function. Inspect the installed package's exports and test the actual exported contract; do not mistake namespace shape for a broken driver. Resolution/import failure remains a real packaging failure.

Then start the isolated production artifact with mocks disabled, a synthetic unreachable DB URL and an ephemeral loopback port. Exercise a known no-database not-found route twice, checking expected HTTP 404, application identity, absence of startup/SSR errors and clean shutdown. Exercise emitted static assets separately and compare hashes. This proves bounded SSR/packaging, not data-backed routes, hydration or authenticated integrations.

## Conditional Vite/Nitro repairs

Observed with AlphaRunner's dotenv 18 / dotenv-cli 11 dependency combination: both packages expose `dotenv`, but their argument contracts differ. `dotenv -e file -- command` resolved to the wrong binary and failed. Where the installed CLI declares the unambiguous `dotenv-cli` alias, use it consistently in env-wrapped scripts. Regression-test fixture loading, expansion and child exit propagation; do not expose real env contents.

Observed with MSW 3: a top-level server import made production no-mock SSR open an absent bundled `llhttp.wasm`. Guard the dynamic import BEFORE importing MSW, retain shared in-flight initialization for concurrent callers, propagate/retry initialization failures, reset teardown state, and await initialization at the actual server entrypoint. Unit mocks alone miss this defect; reproduce through the packed artifact.

For Nitro 3 versions supporting `traceDeps`, an external `postgres` import may require explicit `traceDeps: ['postgres']` in the Nitro configuration to ship the package. Verify support in the installed types/current docs, build isolated output, and exercise the inert import above. Do not copy a driver manually into live output and call that a reproducible source fix. Include traced files and symlink membership/targets in the final artifact manifest.

## Hash-bound review must actually stop publication

Freeze source before review. Editing during review can produce a valid verdict for older bytes. Immediately before publication, compare EVERY reviewed file hash with current bytes, including new verifier scripts. Any mismatch means stop and obtain fresh review of the changed scope. Passing tests do not repair a review hash mismatch.

A Python guard followed by a newline and `git commit` is NOT fail-stop: ordinary shell execution can continue after Python exits nonzero. Use separate tool calls for validation and mutation, or an explicit chain:

```sh
python3 verify_review_hashes.py &&
  git diff --cached --check &&
  git commit -m 'fix: scoped repair' &&
  git push origin HEAD:main
```

Authorization for direct-main publication must already exist. Never infer it from this example. Do not rely solely on a final shell exit code; inspect each guard result and the exact published SHA.

If a failed guard was followed accidentally by commit/push, report that accurately. Do not retroactively label the publication independently approved. Stop activation pending current-hash review, preserve published history, and do not force-push to conceal the mistake.

## Late findings invalidate convergence receipts

Finish the planned verification matrix—including external runtime package imports—BEFORE deployment or declaring convergence. When a later probe reveals a new defect or remote main advances, an earlier passing report is historical, not final.

Preserve original backups without overwriting them during retries. Mark the current receipt incomplete/superseded before publishing another convergence claim. Track these identities separately: remote source, primary checkout, build input, installed artifact and running PID. A newer source-only fix does not update the older running artifact.

Reserve verification budget for final-main build, inert import, cold SSR, activation, fresh managed-file comparisons and receipt readback. Avoid premature multi-project receipt generation while packaging verification is still incomplete. On interruption, return the actual partial state and identify stale reports explicitly rather than leaving a success report as apparent authority.
