# Read-only npm compatibility evaluation

Use when evaluating maintenance holds without installing dependencies, editing candidate source, or activating runtime. Deliver evidence JSON at the authorized report path and concise findings. Do not silently expand evaluation into migration.

## Procedure

1. Read candidate manifests, lock ownership, maintenance notes, adapters, and exact patch guards. Record HEAD and existing dirty state; preserve unrelated work.
2. Fetch live npm packuments (`https://registry.npmjs.org/<encoded-package>`). Record checked-at, dist-tags, highest non-prerelease versions per relevant major, publication times, peers, optional-peer metadata, engines, dependencies, exports, and tarball URLs. Dist-tag latest and highest stable are distinct; search snippets and old reports may be stale.
3. Check relevant Node executables by absolute path. Distinguish default host, isolated maintenance toolchain, and declared supported-runtime floor. A release can be admitted on the isolated toolchain while excluding a supported host. Do not mislabel a support-policy hold as an unavoidable install failure.
4. Fetch published tarballs into memory with urllib + tarfile. Inspect members without extracting, installing, or importing SDK runtime code. Compare actual export maps/declarations against consumer imports, not peers alone.
5. Inspect compatibility adapters' own imports/prop transformations AND consumers bypassing the adapter. A published single-component adapter is not package-wide compatibility. Separate import-path fixes, prop transformations, removed compound controls, assets/styles, and semantic regressions. Check CSS exports before claiming removal. Exclude Tailwind source-scan paths from unresolved JavaScript import counts.
6. Execute an existing compiled-source patch against published source using an in-memory filesystem shim: intercept filesystem read/list/write only, preserving replacement/guard logic. Do not execute downloaded SDK code. Strip a shebang before embedding source after a harness prelude. Probe a known-compatible published version as positive control and latest relevant majors as negative cases. Capture exact errors and expected/actual match counts.
7. Write structured evidence: supported/latest stable versions, blockers, commands/URLs, local file:line pointers, actual probe results, narrow revisit conditions, and limitations. Validate/read back JSON and check every conclusion against evidence. Do not imply builds, fresh installs, or live messaging were verified when only declarations/guards were exercised.

## Narrow revisit gates

- Peer hold: stable consumer explicitly widens peers, then strict install and real lint/type-aware checks pass; no waivers.
- Engine hold: authorized support-policy/runtime change admits all supported runtimes, then fresh frozen install and relevant suite pass.
- UI/API hold: authorized source migration fixes adapter/direct-consumer imports and behavior; affected typechecks/builds and semantic regressions pass. A version bump alone is insufficient.
- Patch hold: prove upstream equivalent behavior and deliberately retire the patch, or migrate patch guards/algorithm with real mixed-content fixtures. Follow separately authorized live roundtrip/restart gates if required.

## Historical example: Hermes candidate, 2026-12-15

These are dated observations, NOT pins to reuse without querying:

- UI2 2.0.1 removed `./ui/*`; candidate UI1 adapter itself imported those paths. Canonical Button used `variant`, not `hierarchy`, and removed `size=icon`. Published `components/button-compat` covered button variants/sizes, not all controls or existing hierarchy translation. Real source migration was required. `styles/fonts.css` and `styles/globals.css` remained exported.
- eslint-plugin-react7.37.5 excluded ESLint10. Shared ESLint/@eslint/js9.39.5 remained supported; independent web could use ESLint10.17.0.
- jsdom29.1.1 admitted host Node24.12; jsdom30.1.3/31.3.0 required `^22.22.2 || ^24.15.0 || >=26.0.0`. Separate maintenance Node22.22.3 already qualified: support-policy distinction matters.
- Spectrum8.0.0 passed existing mixed-attachment patch in memory. Latest8.2.2/9.3.1/10.0.0/11.2.0/12.18.0 failed `expected exactly one rebuild text capture match, found 0`. Both mapper names remained but delegated to shared `buildContentMessage`/ordered-parts logic. Guard failure proves current patch incompatibility, NOT that upstream still loses mixed text; test semantics before reworking versus retiring patch.
- typescript-eslint8.76.0 still peered TypeScript `>=4.8.4 <6.1.0`, excluding TS7; TS6.0.3 remained compatible.

Evidence example: `/home/john/.hermes/reports/dependency-maintenance-20261215/hermes-compatibility-current.json`. Probe/verification scripts beside it illustrate the in-memory workflow; review before reuse and refresh all registry facts.
