# Diagnosing a systemd-dependent web app returning 502

Use this when a reverse-proxied app is down after boot and its user service depends on a locally managed database.

## Tight loop

Probe every boundary before changing anything:

1. Public URL status and timing.
2. Local upstream port.
3. Reverse proxy service state (confirm whether it is a system or user unit).
4. App user-unit state and dependency failure.
5. Database user-unit state, readiness port, and journal.

A public `502` plus a dead local upstream usually means the proxy is healthy and the app is not listening.

## PostgreSQL stale-lock trap

A reboot or overlapping startup path can leave:

- `$PGDATA/postmaster.pid`
- the Unix-socket lock, e.g. `.s.PGSQL.5432.lock`

Do not trust `pg_ctl status` alone: it may only test whether the PID in `postmaster.pid` exists. Linux can reuse that PID for an unrelated process, producing a false “server is running.”

Before moving stale files aside, verify all three:

1. No PostgreSQL process owns the recorded PID (`/proc/<pid>/comm` and `cmdline`, not only `kill -0`).
2. The configured TCP port is not listening.
3. No actual `postgres` process is running for that data directory.

Read the PostgreSQL log to distinguish a live competing postmaster from stale artifacts. When safe, move both lock files to timestamped paths under `/tmp` rather than deleting them immediately, then start the database service.

## Dependency recovery

If the app unit has `Requires=<database>.service`, its failed boot job is not automatically retried when the database later recovers. After the database is ready:

1. Reset failed states if needed.
2. Start the database service.
3. Verify with `pg_isready` and the listening port.
4. Start the app service explicitly.
5. Verify local HTTP first, then public HTTP.
6. Compare response status and byte count at both boundaries.

## Report truthfully

State the causal chain: stale/competing database startup artifact → database unit failed → required app unit did not start → proxy returned 502. Separate unrelated warnings (such as a stale production build) from the outage restoration; do not rebuild or deploy merely because a warning exists.