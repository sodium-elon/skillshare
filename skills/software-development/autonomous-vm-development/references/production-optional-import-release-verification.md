# Optional runtime imports and canonical release verification

## Production import failures hidden by green tests

A successful production build and active systemd unit do not prove the lazy server request module can initialize. Probe the actual homepage immediately after canonical activation. In the Saveatrip repair, the build and restart exited zero, but the first request returned HTTP 500: a static MSW 3 server import evaluated an interceptor referencing an unemitted `@mswjs/llhttp/llhttp.wasm`, even though production had `MSW=false`.

Trace the complete import chain before changing packaging. A runtime guard inside an initialization function cannot prevent evaluation of its static imports. For an optional mock runtime, conditionally import its module at the server entry boundary only when `process.env.MSW === 'true'`; await initialization before constructing/serving requests. Verify target support for top-level await. Do not copy a missing binary into the live artifact or enable mocks in production to silence the symptom. This remedy isolates the disabled production path; it does not prove packaged mock-enabled deployment works.

### Regression loop

1. Mock only unrelated DB cleanup and framework server construction, avoiding real production operations during module import tests.
2. Spy on the optional module factory as well as its initializer. Import the real entry with mock mode disabled and assert the optional module was never evaluated. Observe this test fail against the static-import baseline.
3. Assert explicitly enabled mode still initializes its runtime. Prefer an unset-variable case too when default production behavior matters.
4. Apply the minimal conditional import. Run canonical lint, both relevant typechecks and the full unit/browser suite, not a unit-only substitute.
5. Independently review final changed-file hashes, publish the follow-up SemVer patch through normal protections, sync authoritative main and activate only through the user's authorized canonical deployment command.
6. Probe homepage and emitted assets again. Preserve the earlier failed activation in evidence rather than reporting only the final green run.

## Gate and verifier discipline

- Current explicit all-repairs/merge/deployment authorization is not a request for another generic approval. Do not infer server-side protection from an old summary, a 404 protection endpoint, or an inaccessible rules endpoint. Try the ordinary head-guarded merge without admin bypass; honor real enforced checks/reviews. Never impersonate the user to manufacture approval.
- When the user restricts activation to `pnpm deploy`, do not replace it with a hand-built promotion or standalone restart. A further necessary repair can land as another reviewed, versioned PR and use the same canonical command. Health failures still require prompt recovery through an authorized route; do not silently expand activation scope.
- Preserve normal pre-push checks. For noninteractive pnpm hooks, carry the verified installation's store configuration and `CI=true` when appropriate; do not disable hooks to work around automatic-install confirmation behavior. Recheck source/lockfile status after package-manager actions.
- Resolve verification roots with `Path.cwd().resolve()` or an explicit absolute path before deriving sibling backup/live locations. `Path('.').parent` is still `.`. Require nonempty inventories: two nonexistent roots can both yield empty maps and falsely compare equal.
- Chain preflight assertions and side effects with checked subprocess calls or `&&`. Never let a failed Python preflight fall through to staging/publication.
- Strip ANSI escapes before matching test-result text, and retain actual exit statuses as the primary gate evidence.

## Independent review without a delegation tool

A separate authenticated CLI/agent process can review a supplied frozen diff when no native delegation tool is exposed. Constrain it to technical review; include new untracked tests and the exact hash manifest. Parse a structured verdict fail-closed and compare current/index bytes to the supplied hashes before committing. Distinguish reviewer inspection of supplied data from independently executed tests; echoed supplied hashes are not independently recalculated hashes. If one configured reviewer cannot authenticate, try another already-authorized available backend without changing credentials or global configuration. Do not describe the temporary setup failure as a permanent tool limitation.

## Canonical receipt and scoped report closeout

Verify a nonempty complete artifact inventory, symlink map, tracked source inputs, remote/local main identity, live PID/start time/launcher and stable PID across probes. Fetch the homepage from the direct service, local reverse proxy and public edge, then hash the JS/CSS paths actually referenced by those pages against emitted artifact bytes. Browser smoke should verify rendered content, console exceptions and whether a service worker is intercepting production requests. Distinguish nonblocking favicon failures from application failures.

Archive the old canonical receipt and atomically replace it only after successful probes. Read it back and hash it. For a shared multi-project report, replace only the owned project's section, assert all other sections are unchanged, and do not rewrite another owner's aggregate status. Include canonical build command/exit/log hash, source commit/version, independent-review identity, rollback path, initial activation failure if any, final runtime proof and explicit verification limits. A metadata repair after a healthy deployment needs no additional restart.
