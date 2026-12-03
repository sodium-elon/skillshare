# Palladium / Tungsten Architecture Snapshot

Captured from John during session setup. IP addresses are examples and may change.

## Machines

- Host machine: `Tungsten`, Ubuntu Desktop, physical LAN host.
- Hermes VM: `Palladium`, minimal headless Ubuntu Server.
- Virtualization: native KVM/QEMU Linux VM, not Docker/containerized runtime.
- VM networking: NAT through virtual gateway, example gateway `192.168.122.1`.
- Example host IP: `192.168.0.187`.
- Example VM internal IP: `192.168.122.153`.
- Remote access: John connects from an external laptop on the local network via SSH Jump Host through Tungsten.

## Engineering Implications

- Do not assume Docker/container constraints when diagnosing filesystem, networking, processes, ports, or service lifecycle.
- For service exposure questions, distinguish VM-internal address, host LAN address, and NAT/jump-host path.
- IPs are mutable; verify live network state before using them in commands or documentation.
- Prefer local VM commands for repo work, builds, tests, and MCP servers unless the user specifically asks for host-side work on Tungsten.

## Communication Preference Coupled to This Environment

John expects autonomous engineering inside Palladium: inspect, edit, run, verify, and report actual output. He prefers respectful bluntness, strong UX judgment, and no sugarcoating.
