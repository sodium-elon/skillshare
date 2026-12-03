# Hermes Dashboard on Palladium: access pitfalls

This reference captures a concrete debugging pattern from a Palladium dashboard access session. It is not a permanent IP record; IPs can change.

## Observed symptoms

- `hermes dashboard --host 0.0.0.0 --port 9119 --no-open` refused to bind because the non-loopback dashboard auth gate engaged and no auth provider was configured.
- Retrying with `--insecure` failed with `address already in use`.
- `curl http://127.0.0.1:9119` returned an empty reply and SSH printed `channel ... open failed`.

## Actual cause

Port `9119` on Palladium was held by an SSH local-forward process, not by the dashboard:

```text
LISTEN 127.0.0.1:9119 users:(("ssh",pid=...,fd=...))
ssh -L 9119:127.0.0.1:9119 john@palladium
```

That tunnel had been started from the wrong side, creating a loop: connections to Palladium's local port 9119 went into SSH, which then tried to connect back to Palladium's local port 9119 again. The result looked like a broken dashboard but was really a tunnel loop.

## Verified fix pattern

1. Pick a clean port and start the dashboard loopback-only on Palladium:

```bash
hermes dashboard --host 127.0.0.1 --port 9120 --no-open
```

2. Verify locally from Palladium:

```bash
curl -sS --max-time 3 http://127.0.0.1:9120/api/status
ss -ltnp 'sport = :9120'
```

3. From John's laptop, create the tunnel using an address/alias the laptop can actually resolve. Do not assume `palladium` resolves on the laptop. If Palladium is only reachable through Tungsten and the VM NAT IP is currently `192.168.122.x`, the shape is:

```bash
ssh -J john@<tungsten-lan-ip-or-ssh-alias> -L 9120:127.0.0.1:9120 john@192.168.122.x
```

Then browse on the laptop:

```text
http://127.0.0.1:9120
```

## Communication pitfall

When the user is on a laptop, `ssh john@palladium` may fail with `Could not resolve hostname palladium`. Avoid presenting that as the default unless you have evidence that the laptop's SSH config or DNS resolves it. Label commands by where they run: laptop, Tungsten, or Palladium.
