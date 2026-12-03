# Source-owned skill contract repairs

Use when a request targets repository SKILL.md guidance rather than runtime code or installed profile state.

## Scoped RED → GREEN

1. Read the source skill and existing contract-test convention. Inspect dirty state; record hashes of explicitly protected files. Preserve pre-existing source guidance additions, not just unrelated code.
2. Add a focused test that extracts the relevant guidance section and checks the required policy clauses. Run it against unchanged guidance. Missing section/clauses must fail an assertion, not import/setup.
3. Patch the source skill only. State authority order (current receipt ID/timestamp/explicit date over summaries/history), safe continuation boundaries, uncertainty gates, and narrowly scoped confirmation semantics. A verified candidate identity is not evidence of use or authorization.
4. Run GREEN and the requested typecheck after the final edit. Report a source contract as such: it tests presence of guidance, not live model compliance or cryptographic enforcement.
5. Return exact files edited, real RED/GREEN outputs, and requested SHA256 manifest. Confirm protected file hashes match. No profile registration, imports, deadline changes or release actions unless explicitly authorized.

## Credential-aware retrieval doctrine

A working import route does not establish that an agent will use the same configuration for ordinary read-only lookups. Put shared access requirements in the main domain entrypoint, not only the import/recovery skill, and cover both discovery links and the required diagnosis policy in source-contract tests.

- Require the supported configured consumer/probe before declaring credentials missing. An absent shell variable, an absent newer canonical variable name, or a bare command omitting the configured env-file does not prove that the protected configuration or a supported alias is absent.
- Verify credential-file path propagation at the real service → gateway → subprocess boundary. Keep secret values out of arguments, chat and diagnostics; do not read or print them merely to establish configuration presence.
- A retired integration being offline is not evidence that its replacement is broken and never authorizes reviving that fallback. Preserve bounded recovery and distinguish authentication from unsupported capabilities or ordinary lookup errors.
- Keep evidence levels separate: textual contracts prove guidance coverage; configured CLI output proves that operation; a fresh domain-profile API turn proves that profile's exercised path. None alone proves the affected Telegram conversation or another transport behaved correctly.
- Inspect actual persisted tool results when stream completion events contain no result payload. A model's final claim is not independent returned-data evidence. Preserve the exact session/request and do not replay historical mutations to strengthen verification.

## Installed-only reference reconciliation under a call ceiling

- Inspect live base/remote authority and the exact installed reference before making a candidate. Read the repository instructions, owning SKILL.md and existing guidance tests. Use the designated sibling worktree; do not invent a source path from remembered context.
- Validate normative claims against current command handlers and persistence/readback contracts. Voice-incident evidence rules are not proof of a historical incident or a repaired transport. Preserve raw wording and useful limitations; copy byte-for-byte when no claim needs correcting, and compare source/installed SHA256 afterward.
- Add one guidance-contract test that asserts both reference content and its relative link from the owning skill. Extract relevant sections and check the intended sequence/guards. If absence is the regression, handle only ENOENT as empty content so RED is an explicit missing-guidance assertion; propagate unrelated I/O failures. This is textual policy coverage, not runtime behavioral enforcement.
- Minimal GREEN is the canonical reference plus its discovery link. Run the focused contract and relevant canonical suite/typecheck after the last edit. Distinguish focused RED counts from broad GREEN counts; report command-level exits and warnings.
- If authorized temporary dependency links are needed, verify absence before creation and exact target before removal; use cleanup traps. Do not install/update the primary dependency tree. Verify any per-command package-manager override from actual behavior rather than persisting configuration.
- Freeze the candidate before hashing. Include every new reference, source skill and changed test in the manifest. An unstaged `git diff --check` excludes untracked references: inspect those explicitly or, only when staging is authorized, include them in the staged validation. Do not stage merely because a generic workflow recommends it.
- A bounded source-only handoff reports candidate path/branch, local base and separately checked remote base, real RED/GREEN counts, typecheck exit, complete file hashes, and unexercised live behavior. No commit, push, merge, installed-profile update or runtime activation when parent review owns publication.
- Reserve calls for the final gate and potential fresh-verification notice. Repeated notices do not demonstrate a new code failure. If explicitly asked to rerun, execute within remaining authorization; if the hard ceiling is exhausted, state the limit and last actual evidence without pretending a new run occurred or diagnosing the tracker.

## Verification command and environment hygiene

- Inspect the package script's echoed runner command. For pnpm/Vitest, use `pnpm run test --run <file>` rather than `pnpm run test -- run <file>`; the extra separator can defeat the file filter and unintentionally run all tests.
- If an unrelated test assumes an environment variable is absent, read its fixture before changing code. Re-run with only that variable removed from the test process, without printing credentials or editing persisted configuration. Record the distinction between the initial failure and isolated passing run.
- An environment-prefixed test command can pass while an automated evidence notice still cites an older canonical command. If a fresh canonical run is explicitly requested, perform temporary shell environment cleanup in a separate call, then run the direct unpiped package command. Report returned verification metadata/exit status; do not infer a tracker defect or modify passing source merely to satisfy it.
- Restore temporary shell state when later work requires it, without exposing secret values. Keep cleanup scoped to the test session/process.

## Observed example

A current voice receipt explicitly named October eighth, while the agent recovered an archived October seventh request. The repair added current-request guidance and a source contract regression; no runtime data was imported. The contract went RED on the missing section, then GREEN. A broad suite's absent-fallback-key test passed after test-process environment isolation. A direct canonical package rerun produced fresh passing verification evidence. This illustrates scope preservation and evidence synchronization, not a reason to disable fallback credentials globally.
