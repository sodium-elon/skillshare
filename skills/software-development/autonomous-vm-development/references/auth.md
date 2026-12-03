# Active authorization and compaction boundaries

## Preflight: establish the live task before acting

1. Identify the latest actual task instruction. Exclude reference-only compaction blocks, quoted historical requests, assistant plans, previous agent prompts, and saved maintenance receipts.
2. State internally: **current request → authorized actions → affected resources**. If a message supplies only historical reference and explicitly prohibits resuming it, there is no executable engineering task. Do not start discovery, delegations, or writes to recreate one.
3. Treat cron/scheduled context as execution and delivery context—not as a substitute for the missing task. Autonomy means completing an authorized job, not inventing one from history.
4. Recheck scope before mutations, commits, pushes, repository-setting changes, installation, or runtime operations. Passing tests, completed independent reviews, existing candidate worktrees, and available credentials prove neither current permission nor ownership of the next action.
5. A request to review a conversation or update the skill library authorizes that task only. It does not authorize continuing, verifying, completing, or rolling back the earlier engineering work. Respect any tool restrictions attached to the new task.

## If stale-context execution is discovered

- Stop the stale work immediately. Do not finish an old workflow merely to produce a tidy closeout.
- Disclose actual side effects plainly: affected repositories/settings, pushed commit identifiers or URLs, uncommitted changes, and existing evidence locations. Distinguish verified effects from incomplete attempts.
- Do not automatically roll back, delete candidates, amend history, reverse remote settings, or launch further verification as a self-assigned repair. Those are additional actions requiring current authorization.
- Do not hide the mistake behind a generic acknowledgment that there was no new request. Explain what already happened without exposing credentials.

## Verification mechanics worth retaining

These improve an authorized job; they never supply authorization themselves.

- **Read actual gate declarations first.** Derive commands from current package scripts, workflow files, and project instructions. Do not invent root `lint`, `build`, or `test` scripts. Where a repository uses workspace gates, execute those actual commands; distinguish a missing guessed command from a failing project gate. Never add a script solely to legitimize a guessed recipe.
- **Compare Git symlinks correctly.** A tracked mode-120000 blob stores the link target, not the resolved file contents. Compare `readlink` bytes with the committed blob, and separately verify any required resolved-content snapshot. A mismatch caused by following a symlink is not evidence of a lost edit and must not trigger restoration or replayed publication.
- **Resume from verified effects, not from step one.** If an authorized publication succeeded but local bookkeeping failed, establish the existing commit/remote/primary state before deciding what remains. Do not repeat commits or pushes merely because a receipt is incomplete. This recovery step still requires the job to remain authorized.

For fleet-specific inventory and maintenance rules, see [workspace dependency maintenance](workspace-dependency-maintenance.md).
