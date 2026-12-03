# Actual-version merge and post-playback chatter notes

Session-derived notes for voice-stack/Alexa music work.

## Actual-version merge pattern

When John says to merge the "current actual version" to main, treat the live/tested branch as the source of truth, not whichever upstream PR happens to be open.

Checklist:

1. Identify the repo, all remotes, current branch, branch tracking, and recent commit graph.
2. Run the full suite on the branch that represents the actual version before moving main.
3. Watch for test-count shrinkage: a passing suite with fewer tests can mean a regression file was accidentally deleted or untracked. Restore/recreate missing regression tests before committing.
4. If cherry-picking onto another main fails because that main lacks the live voice-stack baseline, do not force a giant upstream reconciliation as part of a simple merge request. Use the authorized deployment remote/main or stop and ask whether upstream should be reconciled separately.
5. Prefer a fast-forward merge from the tested actual branch into the authorized main when possible.
6. Push, then verify the remote SHA with `git ls-remote <remote> refs/heads/main` and report the exact commit and test result.
7. Close or clearly comment on accidental/conflicting PRs so GitHub does not show a misleading pending merge.

Useful commands:

```bash
git remote -v
git branch -vv
git log --oneline --decorate -5
git status --short
python -m pytest -q
git checkout main
git merge --ff-only <tested-actual-branch>
git push <authorized-remote> main
git ls-remote <authorized-remote> refs/heads/main
```

## Alexa playback chatter boundary

A successful `play_alexa_media`/Apple Music dispatch followed by a verbose spoken final answer is not a confirmation bug; it is post-playback chatter. Diagnose it separately from duplicate inbound routing and delayed Yes/No confirmation.

Trace:

- HA Assist heard event
- profile route to DJ/music
- DJ tool call / `play_alexa_media` target and result
- HA media_player state/logbook
- final agent reply text and whether it was spoken after playback

Desired behavior for music playback turns: once playback is successfully dispatched, suppress the long final spoken explanation or make it a tiny pre-playback acknowledgement. Do not narrate trivia after music starts unless the user asked for explanation rather than playback.
