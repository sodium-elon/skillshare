# Formatting-only drift and fresh gateway capability evidence

## When to use

A quoted convergence audit reports installed Python mismatch, stale plugin activation metadata, or an installed-only data file. Treat these as separate evidence classes, not automatic source defects or reasons to restart everything.

## Formatting-only Python reconciliation

1. Verify clean primary HEAD equals the live declared release-main SHA. Resolve the authoritative remote by repository identity; `origin` can be upstream. Do not probe a guessed `fork` remote when the actual remote map is available.
2. Inventory ALL managed source/installed files plus the old installer manifest. Confirm the current mismatch set before editing.
3. Inspect the textual diff and compare parsed trees:

```python
ast.dump(ast.parse(source_text), include_attributes=False) == \
    ast.dump(ast.parse(installed_text), include_attributes=False)
```

AST equality supports executable syntax equivalence; it does not establish equal source bytes, comments, debugging line numbers or arbitrary source-introspection behavior. Inspect comments and context too. Never discard useful installed-only behavior just because a diff looks cosmetic.
4. For an authorized formatting-only replacement, back up the exact target bytes and existing manifest outside active discovery roots. Record and recheck the inspected target hash immediately before replacement; abort on concurrent change. Prefer a staged, verified atomic replacement.
5. Run the normal installer afterward to adopt the desired released hashes. Do not disable its divergence guard or misuse bootstrap. Its returned `changed: []` can be correct AFTER the explicit one-file reconciliation; report that actual content change separately rather than implying no file changed.
6. Independently verify every managed installed hash against source AND the updated manifest, and prove every non-target file stayed unchanged. Read back the backup and receipt.
7. A formatting-only correction need not trigger an otherwise unnecessary gateway restart. Explain the evidence scope: on-disk source is aligned; no new behavior, live policy turn or physical reply is thereby demonstrated. Apply the consumer's actual loading contract if anything behavioral changed.

## Installed-only data: search the consumer's source authority

Do not assume the owning documentation must be in the same repository as the installed directory. An integration repository can explicitly define private profile-data ownership and consume that file while a separate domain repository omits it intentionally.

For example, a voice integration may own `confirmed_alias` behavior and document an optional `artist-transcription-aliases.json` inside a music profile. Confirm the canonical documentation, actual reader and offline fixture agree. A user-confirmed transcription map is recognition data, not taste/preference evidence or executable source. Preserve it privately; do not copy entries into a public repository, delete it, or invent a new ownership PR when released documentation already supplies the contract. Update the scoped evidence receipt with the authority and consumer instead.

## Fresh capability proof instead of stale activation receipts

1. Inspect current systemd MainPID/start time and actual listener ownership before trusting an old receipt's PID.
2. Discover the configured API endpoint/auth contract in installed source. In Hermes, a profile can configure API port under `platforms.api_server.extra`, while the API key is loaded from its private `.env` at runtime. The initial `/proc/PID/environ` snapshot need not contain variables loaded after process launch; absence there does not prove missing credentials.
3. Read credentials internally with the existing dotenv library and never print them. Preserve actual configuration precedence. Use loopback authenticated **read-only** endpoints supported by the live implementation, such as `/health/detailed` and `/v1/toolsets`; normalize the actual response wrapper (`data`, etc.). Do not submit an agent run or dispatch playback merely to strengthen the probe.
4. Require health PID = current unit MainPID, verify the responding port's listener belongs to that PID, and confirm the expected plugin toolset is enabled/configured with its expected tool names. Recheck installed canonical hashes against current released main.
5. Back up and refresh the established activation receipt rather than adding only an unrelated new receipt filename. Record source revision, observed PID, declared installed hashes, actual capability response and explicit limits. Read it back.
6. This proves current gateway registration/readiness and the attested disk files, NOT every loaded module byte, successful hooks, a policy turn, dispatch acceptance or physical sound. Do not restart an already activated healthy consumer just to replace stale metadata.

## Test external effects before running broad verification

Inspect test setup and relevant test names before invoking a full suite on the configured host. Voice suites can contain real TTS synthesis, service calls or optional device tests; broad tests are not automatically offline merely because they use pytest. Prefer an established isolated/offline gate when no live operation is authorized.

If a full run encounters an external provider failure, retain its real result separately. A later explicitly deselected offline run can verify deterministic coverage, but cannot be called a clean full-suite pass or evidence the provider recovered. Do not edit production/test code or persistent exclusions solely to hide that failure. Synthesis without playback is not a speaker test, but it can still be a network operation and should be discovered before execution.

## Closeout

Keep installation, manifest adoption, live capability discovery and physical behavior distinct. A repair report should state actual content changes, backup location, complete managed-hash verification, test exclusions and unresolved limits. Do not modify daily notification fingerprints to silence unresolved findings; fresh issue-specific receipts let the read-only monitor reassess them legitimately.
