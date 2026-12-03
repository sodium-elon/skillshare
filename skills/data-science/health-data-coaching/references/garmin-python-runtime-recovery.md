# Garmin Python runtime recovery

Use this when a Python-based Garmin CLI crashes before normal application code runs, or when its virtual environment has been executed with a different Python minor version.

## Diagnose before changing anything

Keep system, application, and Hermes runtimes separate. A broken Garmin interpreter is not evidence that Hermes is broken.

```bash
# Exact minimal interpreter probe
/path/to/python -I -c 'import sys, encodings; print(sys.version); print(encodings.__file__)'

# If the interpreter is owned by a Debian package
pkg=$(dpkg -S /path/to/python | cut -d: -f1)
dpkg -V "$pkg"

# Resolve the venv interpreter instead of trusting its directory name
readlink -f .venv/bin/python
cat .venv/pyvenv.cfg
```

Exit 139 plus a checksum mismatch on the interpreter binary isolates corruption below the application layer. Also inspect the venv for cross-minor bytecode (`cpython-311`, `cpython-312`, etc.); those artifacts are evidence that an emergency `PYTHONPATH` workaround contaminated the environment.

## Repair the system interpreter

Reinstall the package that owns the corrupted file, then rerun both the exact probe and package verification. On Ubuntu, a corrupted system Python can also crash APT post-update hooks before reinstall begins. If that happens, bypass only the failing post-invoke hook for the reinstall command, then execute the hook normally afterward to prove recovery.

```bash
sudo apt-get -o APT::Update::Post-Invoke-Success::= install --reinstall -y <owning-package>
/path/to/python -I -c 'import sys, encodings; print(sys.version); print(encodings.__file__)'
dpkg -V <owning-package>
```

Do not replace `/usr/bin/python*` manually and do not repoint system symlinks to a user-managed interpreter.

## Rebuild the Garmin environment cleanly

1. Ask the resolver for the dependency stack's real Python floor/ceiling; do not assume the project metadata is accurate.
2. Pin a supported uv-managed Python in `.python-version`.
3. Encode the supported range in `requires-python`.
4. Generate and commit `uv.lock`.
5. Quarantine the old `.venv`; never reuse its site-packages or set a mixed-minor `PYTHONPATH`.
6. Run `uv sync --frozen` to construct the replacement.

A durable project typically has:

```text
.python-version       # selected supported minor, e.g. 3.13
pyproject.toml        # requires-python excludes unsupported minors
uv.lock               # reproducible dependency graph and hashes
```

## Verification matrix

A repair is not complete until all of these pass:

- Minimal interpreter import probe.
- Package integrity verification for a repaired system interpreter.
- `uv lock --check` and `uv sync --frozen`.
- Full unit suite and `compileall`.
- No cross-minor bytecode in the new environment.
- A real authenticated Garmin read (for example `auth check`), without `PYTHONPATH` or `PYTHONHOME` overrides.
- Delete/quarantine the rebuilt environment and recreate it once more from the pin and frozen lock; rerun tests and authentication. This proves the recovery path rather than merely producing one lucky environment.
- Verify Hermes separately and leave it unchanged when its own interpreter and doctor checks are healthy.

## Scheduled session maintenance

When a Garmin CLI session needs proactive maintenance, keep the watchdog deterministic and versioned with the CLI project. A profile-local cron script should be only a thin absolute-path wrapper so recovery logic is tested and committed with the application rather than drifting inside profile state.

A robust script-only cron follows this order:

1. Probe the CLI executable (`--version`) with `PYTHONPATH` and `PYTHONHOME` removed.
2. If the executable or venv is missing or broken, run `uv sync --frozen` from the pinned project.
3. Run `auth check`; a healthy tick exits silently.
4. Acquire a non-blocking `flock`, then recheck to close the recovery race.
5. Make exactly one bounded `auth login` attempt using the external environment file.
6. Verify with another `auth check`; print only actionable failures to stdout.

For a stateless CLI, do not restart an unrelated long-running MCP service after refreshing the CLI's separate token store. Conversely, do not claim MCP consumers have migrated merely because the CLI watchdog is healthy; CLI and MCP sessions can remain independent during a migration window.

Test the watchdog with a fake CLI that records calls: cover the silent healthy path and invalid-session → one login → verified path. After wiring the profile wrapper, trigger the actual cron job and inspect its recorded status. Hermes cron output artifacts contain a metadata header even for empty script output, so verify `Status: silent (empty output)` rather than asserting the markdown artifact itself is zero bytes. Update the cron job's name and workdir when moving it to the CLI project.

## Self-healing boundary

For a project venv, the correct lightweight recovery mechanism is reproducibility: `uv sync --frozen` reconstructs a missing or damaged environment from declared state. Do not add a resident watchdog or automatic root-level package reinstaller unless there is evidence of recurring corruption and the user explicitly wants that operational policy.
