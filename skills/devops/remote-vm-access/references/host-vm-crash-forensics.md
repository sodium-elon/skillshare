# Host/VM crash forensics

Use this when a VM appears to have “crashed,” especially when the VM runs under libvirt on another Linux host.

## First establish whether anything actually crashed

1. Normalize the user’s wall-clock time to both host and guest time zones. A host in CEST and a guest in UTC can make one event look two hours apart.
2. Compare `journalctl --list-boots`, `last -x -F`, `uptime -s`, and `who -b` on **both** host and guest.
3. A service can log `Failed with result 'exit-code'` during an intentional restart while the replacement starts immediately. Continuous journal traffic and unchanged boot IDs prove this was not a machine crash.
4. Distinguish:
   - one service restart;
   - guest-only reset;
   - hypervisor/host reset that takes every guest down;
   - network outage with both systems still running.

## Timeline reconstruction

For the suspected window, inspect:

- host system and kernel journals;
- guest system and kernel journals;
- `systemctl --failed` and service-specific journals;
- libvirt/QEMU domain log;
- sysstat history (`sar`) immediately before the cutoff.

A graceful shutdown has stop targets, SIGTERM handling, filesystem unmounts, and an explicit QEMU shutdown reason. An abrupt final ordinary log line followed hours later by a fresh boot, EXT4 orphan cleanup, dirty-bit warnings, and journal replacement proves an unclean interruption but does **not** identify whether it was power loss, reset, firmware lockup, or a kernel failure that could not flush logs.

## Do not mistake damage for cause

After a hard host reset, a QCOW2 guest image may report refcount mismatches and rebuild its refcount structure. Treat this as crash fallout unless storage telemetry shows errors preceding the outage. The same applies to PostgreSQL recovery and stale PID/socket locks inside the guest.

## Ranked evidence checks

1. **OOM/load:** kernel OOM messages, killed processes, `sar -r/-S/-q`, blocked tasks.
2. **Thermal/CPU/GPU:** thermal shutdowns, MCE/RAS/EDAC, watchdog, panic, hung-task, GPU reset/fault.
3. **Storage:** NVMe SMART, error log, temperatures, media-integrity errors, unsafe-shutdown count, and, only with authorization, a short device self-test. A high unsafe-shutdown counter records history; zero media errors plus a passing self-test argues against the SSD as the immediate cause.
4. **RAM:** unrelated processes segfaulting on different CPUs can suggest memory instability, but first correlate timestamps with package upgrades. Generators and daemons invoked while libraries are being replaced may crash from transient package-state inconsistency. Verify packages and use a live `memtester` pass only as screening; a clean live test is not equivalent to an offline full-memory Memtest86 run.
5. **Power/firmware:** no logged panic/OOM/I/O/thermal event plus a dead-stop journal and dirty filesystem raises power loss, forced reset, motherboard, PSU, or firmware lockup. Check pstore; an empty pstore means no persistent crash record, not that the kernel was innocent.

## Failure time is not recovery time

If the user says they forcibly restarted the host hours after it became unavailable, record two separate events: last observed activity / suspected hang, and manual recovery reboot. An unclean filesystem after the latter cannot distinguish an initial power interruption from a powered-on lockup. Last journal timestamps bound observable activity, not the precise instant or mechanism of failure; buffering and logging cadence can make host/guest final entries differ.

Use the failed boot's kernel version, not `uname` from the recovered boot, when investigating regressions. A pending kernel update loaded during recovery is a changed condition, not proof the hang was fixed.

## Last commands versus last log messages

Collect these as different evidence classes:

1. **Execution records:** timestamped sudo `COMMAND=`, audit `EXECVE` / `USER_CMD`, cron `CMD`, or properly timestamped shell history. Check the actual window and redact credentials before displaying command strings. Missing records do not prove nobody executed a command.
2. **Completed jobs:** systemd starting/finished entries establish that a named unit ran and returned; current `systemctl show UNIT -p ExecStart -p FragmentPath` can explain its present definition. Label current definitions as current unless historical unit contents are verified. Do not copy current-boot execution timestamps into the failed boot's timeline.
3. **Application messages:** a long-running process may emit a heartbeat or reconnect message without a new user command. The final message is neither a complete process-execution audit nor causal attribution.

Useful bounded read-only probes, run on each owning machine with an explicit boot and local-time window:

```sh
journalctl -b -1 --since 'YYYY-MM-DD HH:MM:SS' --until 'YYYY-MM-DD HH:MM:SS' -o short-iso --no-pager -n 80
journalctl -b -1 --since 'YYYY-MM-DD HH:MM:SS' --grep='COMMAND=|EXECVE|USER_CMD|Accepted publickey' --no-pager -n 40
journalctl -b -1 -t CRON --since 'YYYY-MM-DD HH:MM:SS' --no-pager -n 30
```

Discover actual remote branch/host/unit names before operating on them; do not infer a remote identifier from a local alias. Prefer bounded Python file parsing for remote history and logs rather than dumping entire histories or secrets. Timestamp-less history and file modification dates cannot date individual commands.

## Audio logs: wake detection is not command capture

Inspect the exact source line emitting `Streaming`, `Detected`, or similar wording, then correlate the corresponding service's journal in the incident window. In a Wyoming-style wake pipeline, an always-armed microphone feeds a **local detector** before the wake phrase; a detected event invokes a notification; post-wake speech capture is another stage.

A listener can retain the microphone process and reconnect the detector client on a timer. If `Streaming ... -> tcp://127.0.0.1:PORT` is logged upon reconnect, repeated messages are connection lifecycle evidence, not repeated wake phrases. Report absent detections only for the inspected services/time window. Loopback transport alone establishes neither cloud upload nor a system-wide privacy guarantee. Do not replay audio, disarm wake detection or alter follow-up policy to investigate a historical log.

## Why an enabled crash service may produce no dump

Read the failed boot's `kdump-tools` journal, persistent crash storage, and current capture state separately:

```sh
journalctl -b -1 -u kdump-tools --no-pager -n 20
sysctl kernel.watchdog kernel.nmi_watchdog kernel.hardlockup_panic kernel.softlockup_panic kernel.panic
```

Also inspect `/sys/kernel/kexec_crash_loaded`, pstore and crash-directory metadata without triggering a crash or opening a hardware watchdog device. A loaded crash kernel does not force a hung kernel to panic. Lockup-panic settings of zero mean those detector paths are not configured to request a panic, but current settings do not establish the failed boot's values. Hard firmware/CPU locks may evade detection or prevent dump capture even when configured. Changing panic/watchdog policies, triggering SysRq, stress testing or rebooting requires separate authorization.

## Mapped native executables: stronger proof than a deleted path

A process retaining `/path/runtime (deleted)` after an atomic runtime repair is not by itself proof it runs damaged bytes. Read and hash `/proc/PID/exe`, compare with the current disk executable, and bind both to retained damaged/trusted same-version repair hashes where available. A mapped hash matching the known damaged binary and disk hash matching the repaired distribution establishes a concrete stale native-runtime mismatch. It does not prove that runtime caused an unrelated host freeze, and disk replacement does not activate existing consumers. Keep any scoped restart/retirement decision separate from read-only diagnosis.

## Retrospective integrity evidence before proposing future monitoring

When the user wants the cause of an existing incident, exhaust surviving evidence rather than repeatedly proposing logging for the next crash. Compare separately persisted rsyslog/kernel files with journal cutoffs, inspect dated QEMU lifecycle records and existing package-change history, and distinguish present package-checksum verification from failed-boot loaded bytes. Do not infer a separate guest's exact freeze time from its recovery startup alone.

If a trusted same-version executable repair predates the incident, preserve and hash the damaged backup and repaired file, then inspect the recorded differing offsets. Single-bit XOR patterns clustered within a file page justify a memory/data-integrity hypothesis, but cannot identify a DIMM, physical address, original corruption mechanism, or causal link to a later hang. Software writes, CPU/cache/controller and storage paths remain alternatives. A file page is not a physical RAM page. Check existing EDAC/RAS/SMBIOS error records without treating absent counters or default Type=OK as a clean memory test; DDR5 on-die ECC is not system-level ECC reporting. An offline memory test can investigate this existing lead but requires explicit host/VM downtime authorization; never silently start stress tests or claim RAM failure from bit patterns alone.

## Reporting standard

State separately:

- what happened at the user’s requested time;
- the timestamp of the actual last reboot/crash;
- what is proven (for example, unclean interruption);
- what is ruled out by evidence;
- what remains only a ranked hypothesis.

Never call a disk “the cause” because its guest image needed repair after the host vanished. Never call RAM bad from a few segfaults without excluding update-time library churn. No logged OOM/panic/thermal event means no such event was found in the inspected evidence, not that those mechanisms are categorically ruled out. When asked for the problem, lead with one sentence separating the working diagnosis from the unknown trigger; do not repeatedly expand hypotheses or turn uncertainty into confidence. Precision is the whole act.
