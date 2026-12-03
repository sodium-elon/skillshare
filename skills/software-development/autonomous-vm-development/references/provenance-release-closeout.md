# Provenance reconciliation and release closeout

Use when a live artifact no longer matches a historical receipt, a reviewed change has not been activated, or an ordered diagnostic queue becomes an implementation/release request.

## Scope and gates

- Preserve the requested project order. Treat review, source repair, publication, installation and activation as separate deliverables. A generic later request to finalize work does not silently waive a standing human GitHub approval requirement. When the current request explicitly authorizes all scoped repairs, normal merge and deployment and rejects routine reconfirmation, proceed under that scope without another generic approval question; distinguish a stale historical hold from a real current enforced gate. Never bypass required reviews or manufacture human approval.
- Inspect actual GitHub reviews, comments and merge actor on the exact source revision. An agent-authored merge or an independent technical review is not the user's GitHub release approval. Do not submit approval as the user's account to manufacture that gate.
- If a local-only repository needs a GitHub review route, obtain permission before publishing it or creating a remote. Verify privacy, author identity and reviewer access. Choose permission levels supported by the repository type; an administrative account elsewhere is not automatically an administrator of a new personal repository.
- If GitHub rejects server-side protection because of the repository's current capabilities, preserve privacy and subscription settings. Record that server enforcement is absent, and continue to hold merge/deployment for actual approval. Do not claim a configured hard gate that the API refused.

## Existing bundle versus new release

1. Freeze the current emitted-file inventory, symlink map, process identity and original receipt. Retain the historical receipt's build date/revision as historical evidence.
2. Read the canonical build command, configuration and launcher. Check the effective output directory after environment loading; a default output path alone is not enough. Build in a separate, explicitly selected directory. Use the intended production mode and environment rather than assuming a local build is equivalent.
3. Compare complete inventories, not just selected hashes. A successful rebuild that differs from the live bundle does not recover the live bundle's historical source revision. Keep that provenance unknown, or deploy a newly traceable release within authorization.
4. Inspect emitted symlinks. Ordinary directory copies can dereference package aliases and add files. Preserve intended links, validate their targets remain inside the artifact, and compare both file hashes and link maps before switching production.
5. Derive runtime dependency locations from the emitted package and real import path. A build-time external declaration does not prove a package remains external in the final server artifact. Trace/bundling stages may include it. Avoid certifying guessed legacy dependency paths.
6. Exercise candidate startup using the intended environment, followed by local health and actual asset hashes. Where appropriate, verify the packaged database driver with a non-mutating query such as SELECT 1. A static homepage alone does not prove database-dependent behavior.
7. Keep a known-good output and receipt for rollback. Preflight all required metadata inputs before service control. Preserve protected environment files and unrelated installed/source edits.

## Side effects and evidence are separate commit points

- Make preflight commands fail-stop. In a shell, a newline after a failed Python assertion does not prevent the following server command from running; use an explicit successful dependency chain or a checked subprocess orchestrator.
- After a production switch, a later receipt-generation exception does not mean deployment failed or never happened. Inspect current process, served bytes, dependency imports and rollback state before repeating any deployment operation.
- If runtime is healthy and only metadata failed, repair and read back the evidence without needlessly restarting again. If runtime is unhealthy, use the preserved rollback.
- Persist receipts through a temporary file and rename. Include source revision/input hashes, build command, emitted files and symlink scope, actual PID/health, rollback location, and verification limitations.
- Reconcile the canonical wrapper receipt consumed by the daily audit, not only a detached proof under `~/.hermes/reports`. A successful release report does not automatically supersede stale `operational-verification.json` or `native-plugin-activation-verification.json`. Before updating, revalidate the complete declared hash scope, authoritative source and current process/unit identity; archive the original receipt outside active scope. Preserve original build dates, historical test/version observations and explicit limits. An observation refresh is not a new build or proof of whole process memory. Retired components need explicit retirement/current-owner evidence, not fabricated active PIDs or a restarted legacy service.
- Keep local service, proxy/public edge and client-specific results separate. If one HTTP client receives a denial and another supported client succeeds, record both. Do not weaken TLS/security or alter a working app merely to make clients agree. An edge failure must not erase passing local tests or prevent recording an already-completed deployment.

## Boot/service orchestration regression pattern

- A systemd active unit, a responding HTTP endpoint and a ready dependency are different contracts. Gate dependent generation on the relevant bounded readiness checks; missing required probe registrations must fail closed.
- Remove retired services from both startup/recovery lists and probe registries. Do not resurrect the old service to silence its validator.
- Test actual orchestration with fake process control, TCP/HTTP boundaries, filesystem quarantine and sleeps. Assert readiness precedes generation, persistent failures and missing probes prevent it, and check-only mode performs no control or generation.
- For a portable RED check, load the unchanged baseline module in an isolated test process and run the new regression tests against it. Keep candidate bytes frozen; do not stash/reset a shared checkout. Distinguish expected baseline failures from candidate failures.
- Never execute recovery mode merely to prove a diagnostic fix. A green check-only invocation is not proof of a real boot recovery, and an old failed oneshot status remains historical until a separately authorized real run supersedes it.

## Independent review and closeout

Freeze every candidate file before review, including workflow files and documentation. If a workflow is added later, review that additional scope without pretending it was covered by the original manifest. Verify returned hashes before commit/publication.

Pending independent review is a checkpoint, not completed verification. Keep asynchronous continuations scoped to their original snapshot and current user instructions. Retain ownership of publication/CI follow-through; do not turn repeated status summaries into a substitute for completing the authorized work.

Final reports should distinguish completed deployment, reviewed-but-not-activated source, a published PR awaiting human approval, and genuinely unknown provenance. Provide verified PR URLs/reviewer assignment and the narrow remaining gate. Never label the whole job finalized merely because its diagnostic checklist finished.
