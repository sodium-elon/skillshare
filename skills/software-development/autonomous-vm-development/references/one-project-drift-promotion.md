# One-project drift promotion

## Scope and authorization

A quoted daily drift report is the task anchor. A request to handle a named project supersedes unrelated voice troubleshooting; “next” continues the project sequence, not the old technical thread. Monitoring is read-only until authorized reconciliation. An explicit instruction to merge the running branch, restore primary main, restart the named service and clean redundant work is an end-to-end deliverable. Respect separately required GitHub approvals and repository protections; report a real blocked gate without repeatedly soliciting already-given permission.

## Two distinct repairs

- **Stale clean main:** inspect live branch/status/remotes/worktrees; query remote main; fetch and confirm `git merge-base --is-ancestor HEAD origin/main`; inspect incoming commits; `git merge --ff-only origin/main`; prove clean status and local/remote equality. This does not establish installed or deployed artifact convergence.
- **Production running a feature branch:** preserve its intended changes by verified promotion, not automatic rollback. Audit all commits ahead of release main, tests and PR head/check state before merging.

## Bounded promotion recipe

Use discovered repo, PR, unit and health URLs; do not copy identifiers from historical examples.

1. Inspect `git status --short --branch`, remotes, stashes and `git worktree list`; inspect systemd WorkingDirectory, ExecStart and PID. Read local instructions and canonical test command. Identify build/install destinations before executing them.
2. Inspect the complete delta and `gh pr view <PR> --json state,isDraft,headRefOid,baseRefName,mergeable,statusCheckRollup`. Compare the PR SHA with the local running branch and fetched remote branch. No checks is not green hosted CI.
3. Run canonical tests on the candidate. If release is authorized and policy gates are satisfied, mark an existing draft ready and merge with an exact head guard: `gh pr merge <PR> --merge --match-head-commit <verified-sha>`. A merge commit preserves ancestry when supported; otherwise use the repository's permitted method and verify equivalence before cleanup.
4. Read back PR MERGED state and merge commit. Fetch release main, switch the primary checkout to main, fast-forward, and verify the candidate is included. Rerun canonical tests on merged main. Build/install only what the actual runtime requires; a stdlib Python service executing source directly does not need an invented build step.
5. Restart only the authorized service. Prove its new PID/start time, active state and `/proc/<PID>/cwd`; probe local then public readiness. When an authorized side-effect-free authenticated protocol probe is available, exercise it too. Do not trigger real notifications or agent work merely to strengthen a health check.
6. Prove clean primary HEAD = fetched release main = directly queried remote main. Inspect hosted runs and follow any release-generated commits before claiming final convergence.
7. Only after runtime success, remove clean obsolete sibling worktrees with `git worktree remove`, then delete proven-merged local branches with `git branch -d` and scoped remote refs. Never force deletion of uncertain work. If the feature branch occupied the primary checkout, there is no extra worktree to remove; switching main and deleting the merged branch is the correct cleanup.

## Evidence wording

Separate tests, PR merge, checkout convergence, service restart, readiness and authenticated behavior. Local/public `status: ok` plus the correct process cwd establish service readiness from the intended checkout, not all webhook behavior. Report no hosted CI if the API returns no checks/runs. Final response should be concise: merged PR link, synchronized main, test result, scoped restart, real runtime checks and actual cleanup.

## Lessons from the reviewed conversation

A stale image-project main needed only a verified fast-forward. The following notifier service executed Python directly from an unmerged feature checkout; its existing draft PR could be merged after canonical tests, then primary main synchronized and the service restarted. Local/public health and process cwd were verified before redundant local/remote feature refs were removed. There was no sibling worktree. These are workflow examples, not current project state or standing permission to deploy.
