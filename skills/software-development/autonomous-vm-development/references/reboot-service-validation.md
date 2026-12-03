# Reboot-time service validation and recovery

Use this pattern when a VM reboot leaves several enabled applications down behind a healthy reverse proxy.

## Failure chain to recognize

A reverse proxy can remain active while upstream applications never start, yielding public 502 responses. A common cause is an early dependency failure:

1. A shared provider such as PostgreSQL fails during boot.
2. Application units with `Requires=` fail with `result=dependency`.
3. Recovering the provider later does not automatically retry those already-failed application start jobs.
4. Each dependent service must be reset/started and then probed.

Do not rebuild or deploy application code to solve a boot-order/service-state failure.

## PostgreSQL stale-artifact trap

After an interrupted start, inspect both:

- `$PGDATA/postmaster.pid`
- the configured socket directory's `.s.PGSQL.<port>.lock` and socket

Do not trust `pg_ctl status` alone: it may treat `kill(pid, 0)` as proof that PostgreSQL owns the PID. After PID reuse, an unrelated process can make a stale PID file look alive.

Quarantine stale artifacts only when all are true:

1. The PostgreSQL TCP port is closed.
2. No `postgres` process command line references the expected `PGDATA`.
3. The PID from each lock file is absent or belongs to a different executable.

Move artifacts aside rather than deleting them, start PostgreSQL, require `pg_isready`, then start dependents in dependency order.

## Validator architecture

Prefer a versioned, testable script plus a user systemd timer:

- User manager must have linger enabled.
- Timer runs once roughly 30–60 seconds after boot so ordinary startup can settle.
- Script keeps an explicit ordered manifest of production services; do not treat development slots as production.
- Healthy services are left untouched.
- Inactive/failed user services get `reset-failed`, `start`, bounded polling, and a real endpoint probe.
- System services such as Caddy are inspected without inventing sudo access.
- One-shot jobs run after their real dependencies are healthy.
- The script exits nonzero with an exact failure list.

## Probe semantics

Use both service state and behavior:

- PostgreSQL/Valkey: TCP or native readiness probe.
- Web apps: local HTTP first, then public route.
- MCP/notification endpoints may legitimately return 404, 405, or 406 at their base transport path; any real 1xx–4xx response proves the listener answered. Transport failure or 5xx is unhealthy.
- A public failure with a healthy local endpoint isolates DNS, TLS, tunnel, or proxy configuration from the application process.

## Functional canaries for pipelines

An `active` unit and an open port are insufficient for multi-stage pipelines such as wake word → microphone → detector → bridge → gateway → STT/TTS. A reboot validator should add a non-destructive behavioral canary or telemetry assertion for each critical pipeline:

1. Verify every stage is alive and connected, not merely that its process exists.
2. Inspect counters/timestamps for evidence that data crosses boundaries; a listener consuming bytes with zero downstream events isolates detection from transport.
3. For audio, take a bounded capture through the exact production source and reject zero signal **and** pathological clipping. Service health must not bless RMS near full scale or a high clipped-sample fraction.
4. Where a live wake phrase cannot be injected safely, report `functional status unknown` rather than `healthy`. Do not trigger audible TTS or record users unexpectedly merely to make a boot check green.
5. Keep deterministic infrastructure checks separate from human-in-the-loop physical verification. The validator may prove capture quality and bridge reachability; only a deliberate spoken test proves wake recognition and audibility.

This prevents the classic false green: microphone, wake service, bridge, and gateway all `active`, while corrupted audio produces zero detections.

## Verification

Use TDD for stale-lock classification and service recovery. Then perform one controlled integration test:

1. Stop a reversible application service.
2. Prove its local probe fails.
3. Run the validator.
4. Prove the service is active and the same probe succeeds.
5. Verify timer enablement and inspect the journal from a manual timer-triggered run.

A reboot is not required to verify recovery logic, but do not claim the timer survived a real reboot until one has actually occurred.
