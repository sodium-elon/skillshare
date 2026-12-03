# Plugin deployment and verification scripts

Reusable patterns for hash-locked deployment of Hermes profile plugins
and restart verification, created during exclusive DJ playback enforcement.

## apply-dj-playback-repair.py

Hash-locked file deployment: verify source SHA-256s before overwriting,
back up current installed files, copy and byte-verify each destination.

```python
#!/usr/bin/env python3
"""Apply reviewed, hash-locked repair files; no restart or playback."""
import datetime, hashlib, json, shutil
from pathlib import Path

manifest = Path('/path/to/deployment-manifest.json')
data = json.loads(manifest.read_text())
root = Path.home() / '.hermes'

# Phase 1: verify every source before touching installed files
for row in data['files']:
    source = Path(row['source'])
    destination = Path(row['installed'])
    destination.relative_to(root)  # safety: must be under ~/.hermes
    assert hashlib.sha256(source.read_bytes()).hexdigest() == row['sha256'], \
        f'Source changed: {source}'

# Phase 2: backup + install + verify
backup = root / 'backups' / f'dj-repair-rollout-{datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%S")}'
for row in data['files']:
    source = Path(row['source'])
    destination = Path(row['installed'])
    if destination.exists():
        saved = backup / destination.relative_to(root)
        saved.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(destination, saved)
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, destination)
    assert hashlib.sha256(destination.read_bytes()).hexdigest() == row['sha256']
    print('Installed and byte-verified:', destination)

data.update(status='installed-byte-verified', backup=str(backup))
manifest.write_text(json.dumps(data, indent=2) + '\n')
```

The manifest is a JSON file with `files: [{source, installed, sha256}, ...]`
produced by a pre-deployment scan.

## verify-dj-music-restart.py

Restart a profile gateway and verify: new PID, health green, plugin toolset
exposed, and competing toolsets (e.g. spotify) disabled.

```python
#!/usr/bin/env python3
"""Authorized DJ-only restart and readiness verification."""
import json, subprocess, time, urllib.request
from pathlib import Path

unit = 'hermes-gateway-music.service'
out = Path.home() / '.hermes' / 'backups' / 'dj-music-restart-verification.json'

def state():
    s = subprocess.check_output(
        ['systemctl', '--user', 'show', unit,
         '-p', 'MainPID', '-p', 'ActiveState', '-p', 'SubState'], text=True)
    return dict(l.split('=', 1) for l in s.splitlines() if '=' in l)

def key_for(pid):
    # Read from /proc/pid/environ, fall back to profile .env
    values = {}
    for item in Path(f'/proc/{pid}/environ').read_bytes().split(b'\0'):
        k, _, v = item.partition(b'=')
        values[k.decode(errors='replace')] = v.decode(errors='replace')
    key = values.get('API_SERVER_KEY') or values.get('HERMES_API_KEY')
    if not key:
        from dotenv import dotenv_values
        env = dotenv_values(Path.home() / '.hermes' / 'profiles' / 'music' / '.env')
        key = env.get('API_SERVER_KEY') or env.get('HERMES_API_KEY')
    if not key:
        raise RuntimeError('API key unavailable')
    return key

r = {'unit': unit, 'before': state(), 'status': 'restarting'}
out.write_text(json.dumps(r, indent=2))

try:
    subprocess.run(['systemctl', '--user', 'restart', unit], check=True, timeout=360)
    deadline = time.monotonic() + 60
    while True:
        after = state()
        try:
            health = json.load(urllib.request.urlopen('http://127.0.0.1:8644/health', timeout=3))
            req = urllib.request.Request(
                'http://127.0.0.1:8644/v1/toolsets',
                headers={'Authorization': f'Bearer {key_for(after["MainPID"])}'})
            data = json.load(urllib.request.urlopen(req, timeout=3))
            supported = [x for x in data.get('data', [])
                         if 'music_playback_dispatch' in x.get('tools', [])
                         and x.get('enabled')]
            spotify = [x for x in data.get('data', [])
                       if x.get('name') == 'spotify' and x.get('enabled')]
        except Exception:
            health = None; supported = []; spotify = []
        if (after['MainPID'] != r['before']['MainPID']
            and after['MainPID'] != '0'
            and after['ActiveState'] == 'active'
            and after['SubState'] == 'running'
            and isinstance(health, dict)
            and health.get('status') == 'ok'
            and supported and not spotify):
            r.update(status='verified', after=after, health=health,
                     dispatcher_toolset=supported, spotify_enabled=False)
            break
        if time.monotonic() >= deadline:
            raise RuntimeError('Gateway failed readiness verification')
        time.sleep(2)
except Exception as exc:
    r.update(status='failed', error=str(exc), after=state())
finally:
    out.write_text(json.dumps(r, indent=2))
    print(json.dumps(r))

if r['status'] != 'verified':
    raise SystemExit(1)
```

Key verifications: new PID, health ok, dispatcher toolset present, spotify absent.

## Gateway service-control boundary

A guard denial is a boundary, not a deployment technique. Do not wrap a denied
restart in a shell script, rename or rephrase it, or switch tools to evade the
decision. Keep activation pending and request a supported approval path or an
externally performed, explicitly scoped Music/DJ restart. Never restart unrelated
gateways as part of Music verification.

Read-only health and `/v1/toolsets` probes do not require service control. The
current toolset response lists entries under `data`; verify the enabled
`music_playback` entry exposes `music_playback_dispatch` and Spotify is disabled.
Tie the listener to the current unit PID, compare all receipt-declared source and
installed hashes, and save fresh additive evidence without relabeling the old
activation receipt. Registration/health is not playback or audibility proof.