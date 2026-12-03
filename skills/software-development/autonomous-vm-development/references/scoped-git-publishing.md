# Scoped Git publishing and activation

## Why this matters

A correct, reviewed patch can still acquire an unnecessary release blocker when
the engineer discovers commit attribution only AFTER publishing and tries an
unrequested history rewrite. Check metadata early; do not turn a successful
commit/push into an unrelated cleanup project.

## Preflight before the first commit

1. Inspect exact worktree, branch, HEAD, dirty index, intended remote and commits
   that the push would include. Keep another worker's files/history out of scope.
2. Read repo-local author settings and effective identities (`git config
   --show-origin user.name`, `git config --show-origin user.email`, `git var
   GIT_AUTHOR_IDENT`, `git var GIT_COMMITTER_IDENT`). Environment overrides can
   make the effective identity differ from configuration.
3. Inspect the authenticated GitHub account and repository access separately.
   A logged-in account does not automatically determine commit attribution.
4. If a verified GitHub noreply identity is required, retrieve its actual account
   ID/login from authenticated account metadata. Do not manufacture a numeric ID
   from memory or copy an unrelated account's address. Prefer repo-local config;
   don't switch machine-wide administrative credentials to solve one repo.
5. Resolve necessary attribution changes before committing. A later cosmetic
   issue does not authorize amend, rebase, force-push, or an empty cleanup commit.

## Snapshot-bound review and publication

- Freeze source/tests/config/docs. Review staged AND unstaged changes plus newly
  added files; an index-only review can miss the final implementation.
- Require a parseable verdict and hash manifest. Compare every reviewed file's
  current bytes AND staged blob with that manifest before commit. Review approval
  is for those bytes, not a branch name or an earlier passing test run.
- If a blocker is found, reproduce it behaviorally, delegate the scoped repair
  when using independent review contexts, run the canonical final suite, and
  re-review the changed scope. Preserve the originally reviewed untouched files.
- Stage explicitly, commit only authorized content, push only the intended ref,
  then compare local HEAD with `git ls-remote <remote> refs/heads/<branch>`.
  Confirm clean working tree and record CI status if CI is part of the task.
- A successful push is not a merge or deployment. Never infer those permissions.

## No post-push metadata detours

If attribution is discovered to be wrong after publication, describe the issue
without pretending the source patch or push failed. Leave the remote history
unchanged unless the user authorizes rewriting. An exact force-with-lease protects
against concurrent changes; it does NOT supply permission to rewrite history.
Don't combine an optional rewrite and required activation in one approval or shell
command: denial of the optional action can otherwise derail the requested release.

Respect tool/user denials exactly. If the denial pauses the workflow or prohibits
further side effects, stop and ask for narrow renewed authorization; do not wrap,
rename or split commands to obtain the denied outcome. Read-only verification may
be separately authorized, but it is not authorization to resume deployment.

## Activation is a separate proof matrix

When explicitly approved, install only the reviewed artifacts, byte-compare them,
restart only the named service/profile, and verify readiness/reconnection. Keep
app deployment, skill installation, gateway restart and HA entry reload distinct;
restarting a gateway does not deploy application code. Don't rerun a user mutation
just to demonstrate a repaired transport. Use read-only probes first and obtain
explicit permission for physical microphone/speaker tests.

Final reporting must state which layers are actually complete: tested, reviewed,
committed, remotely verified, installed, restarted, connected and physically
exercised. State remaining blockers without reviving an earlier stale summary.
Repeated automated verification notices can be answered with a fresh direct test
command and actual exit status; they do not justify code edits, history rewriting
or reopening already completed tasks.
