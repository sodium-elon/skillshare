# Deploying voice_stack changes to the live gateway (Jev-first refactor)

Root lesson: the Hermes gateways load the voice stack from an INSTALLED COPY at
`~/.hermes/plugins/voice_stack/`, not from the development repo. The repo
(`...workspace/<project>.workspace/<repo>/plugins/voice_stack/`) is where you
write/test/commit. Until you copy the changed files over AND restart the owning
gateway, the physical voice path runs the OLD code. A green repo suite and a
pushed branch are NOT live evidence.

## Diagnosing which copy is live

```bash
# Is the installed plugin a symlink to the repo, or a real installed copy?
ls -ld ~/.hermes/plugins/voice_stack

# Does the installed copy carry the new Jev-first seam?  (No match = stale.)
grep -nE "def (resolve|select_route|execute)" ~/.hermes/plugins/voice_stack/music.py
ls ~/.hermes/plugins/voice_stack/music_routing.py   # should exist after deploy

# Byte-for-byte vs the repo (mismatch on the seam-bearing files = stale live copy)
sha1sum ~/.hermes/plugins/voice_stack/{__init__.py,music.py} \
        <repo>/plugins/voice_stack/{__init__.py,music.py}
```

## Deploy (after the user authorizes deploy + restart)

```bash
DEP=~/.hermes/plugins/voice_stack
REPO=<workspace>/<project>.workspace/<repo>/plugins/voice_stack

# 0. Backup the current installed copies
BK=~/.hermes/plugins/voice_stack.bak.$(date +%Y%m%d_%H%M%S)
mkdir -p "$BK" && cp -a "$DEP/"{__init__.py,music.py} "$BK/"

# 1. Copy changed/new files over (add/remove per the actual diff)
cp "$REPO/__init__.py" "$REPO/music.py" "$REPO/music_routing.py" "$DEP/"

# 2. Verify byte-identical to the repo
for f in __init__.py music.py music_routing.py; do cmp -s "$DEP/$f" "$REPO/$f" \
  && echo "$f: identical" || echo "$f: MISMATCH"; done
```

## Restart the owning gateway(s) by systemd --user unit name

Gateways are systemd `--user` services; restarting a service respawns it under a
NEW PID, so never kill the PID directly (you'd fight the manager and miss the
respawn). Find the unit that owns your pipeline, confirm, restart:

```bash
systemctl --user list-units --type=service --all | grep -i hermes
systemctl --user show -p MainPID hermes-gateway.service          # default
systemctl --user show -p MainPID hermes-gateway-music.service    # music profile
systemctl --user restart hermes-gateway-music.service hermes-gateway.service
sleep 6
systemctl --user is-active hermes-gateway.service hermes-gateway-music.service
systemctl --user show -p MainPID hermes-gateway.service hermes-gateway-music.service
```

- Only restart the gateway(s) relevant to the change. Leave the coder gateway
  alone unless the change is for it. `hermes-wake-bridge.service` needs NO
  restart for routing changes (it only does wake detection).
- After restarting, verify the new module imports in the gateway venv:
  `~/.hermes/hermes-agent/venv/bin/python -c "import sys; sys.path.insert(0,'/home/john/.hermes/plugins'); from voice_stack.music_routing import select_route, execute; print('ok')"`
- Tail the gateway logs for clean startup before the user re-tests; check
  `~/.hermes/logs/errors.log` and `~/.hermes/profiles/music/logs/gateway.log`.

## Verification of a successful deploy (before the user re-tests)

- Confirmed: installed files byte-identical to repo (`cmp`), new modules import
  in the gateway venv, affected service(s) `active` under NEW PIDs, no
  `ImportError`/`Traceback` since restart, wake bridge still `active`.
- That proves the new code is LOADED. It does not prove audible playback or real
  Jev semantics — the user's physical "hey Jarvis" test is the final gate.

## Pitfall / historical note

This session: test migration for the Jev-first refactor was completed and the
suite was fully green (297 passed), but the user's physical test "didn't play"
because the committed repo copy had never been deployed to
`~/.hermes/plugins/voice_stack/` (music_routing.py wasn't even installed). The
live gateway had been running the pre-refactor `_classify`-based code the whole
time. Root cause was architectural (two copies), not a defect in the refactor.