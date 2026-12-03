# Approval-aware fleet repair and incident priority

Use when John authorizes repair of an existing drift report and wants the next scheduled check to stop repeating it. This is a repair/verification contract, not permission to mute monitoring or approve unrelated future releases.

## Preserve the authorization and the monitoring contract

- Save the original instruction, incident snapshot, named projects and permitted repair/activation boundaries in an explicit handoff receipt. A read-only audit and its execution handoff must recognize the same current authorization; do not make a subsequent cron ask which of those same repairs John approves again.
- Keep direct current-task authorization distinct from a GitHub review. Enforced protections still apply; inaccessible protection settings do not prove a review requirement. Use the existing source-policy/release guidance for actual gates.
- Interpret “I don't want this at the next cron” as a request to eliminate the condition and repeat-alert defect. Do not pause/remove the monitor, pre-acknowledge delivery, rewrite expected hashes to match arbitrary files, or suppress genuine remaining failures.
- Close the loop with one fresh collection against repaired boundaries and a second unchanged-input state replay. Verify that fixed incidents resolve only through supported positive evidence, unchanged incidents retain their clocks, and a real new failure would remain eligible. Unit tests or an amended prompt alone do not prove the scheduled path is repaired.

## A production regression preempts broad cleanup

If John reports that a repair broke an application, make service recovery the controlling priority. Reproduce the actual failing route, preserve the error, and use [packaged production regression closeout](packaged-production-regression-closeout.md). Documentation ownership, monitor refactoring and unrelated releases must not compete with restoring that service.

Give one actor ownership of that application's live artifact and service lifecycle. The parent can independently test the real route, artifact containment and served bytes, but must not start a parallel hotfix, copy dependencies into live output or restart while a delegated release owner may be swapping the same tree. Transfer ownership explicitly before changing actors. A file-exists/PID guard is useful defense, not a substitute for coordination. If another actor has already restored the app, verify it without a duplicate copy or restart.

Maintain a distinction between an emergency recovery, source correction, final reviewed release, and completed fleet repair. A healthy restored homepage does not close an unfinished monitoring repair.

## Consistent evidence and aggregate closeout

1. Discover each receipt's actual filename, schema, roots, runtime class and canonical service before writing a batch verifier. Do not guess ports or treat a guessed missing filename as a project defect.
2. Verify declared file inventories and hashes, including symlinks where claimed. A relative path requires a declared root or a separately proven immutable source binding; do not silently attach it to whichever checkout is convenient.
3. Correlate actual homepage responses and emitted asset bytes with the intended live artifact. Preserve client-dependent failures as limitations; a normal browser-UA retry is diagnostic, not proof of universal network accessibility. Dynamic SSR body hashes need not match across requests.
4. Snapshot source HEAD, authoritative main, receipt digest and process identity around verification. A concurrent release invalidates the batch's assumed generation; revalidate that project rather than mixing two generations.
5. Recompute the aggregate status from the final per-project results. An old top-level “blocked” label must not survive after its project converges, and a new local success must not erase a different unresolved gate. Read back both levels and every referenced evidence artifact.
6. State completion dimensions separately: source ownership, review/landing, primary reconciliation, build/artifact, active consumer, scheduled collector/state/delivery, and safe retirement. A large passing hash total certifies its declared scope—not all process memory, all networks or the whole task.
7. Retire only task-owned clean candidates with verified merged PRs and exact tree/content equivalence. Preserve unfinished or unrelated work. If the shell's working directory was retired, explicitly rebase subsequent commands to a surviving directory.

Prefer a precise incomplete checkpoint over another all-clear that a user must disprove. Report a verified production recovery promptly, but leave the fleet task open until its remaining source and scheduled-monitor deliverables have real read-back proof.
