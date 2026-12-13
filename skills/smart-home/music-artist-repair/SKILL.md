---
name: music-artist-repair
description: >-
  Diagnose and repair voice music routing, artist recognition, Jev decision
  ordering, candidate retrieval, follow-up context, and safe Alexa dispatch.
  Use for garbled music requests, wrong DB/catalog searches, or voice playback
  failures. Covers DB-backed artist selection and read-only/physical verification.
version: 2.0.0
author: Ria Sunn + Hermes Agent
license: MIT
platforms: [linux]
metadata:
  hermes:
    tags: [voice, stt, music, artist, duckdb, postgres, fuzzy, home-assistant, typesafe]
---

# Voice music routing and artist repair

## User corrections that govern this work

John expects root-cause fixes, not accumulating phrase-specific regex bypasses.
For Hey Jarvis music VOICE turns, his preferred architecture is deliberately
small: Jev judges ONLY whether the request is music-related; on yes, hand the
ORIGINAL recording to DJ Yakkuza, who owns transcription, interpretation,
research and playback. The router must not retain a competing artist decision
tree, catalog repair, raw-command fallback or Alexa dispatch on this path.
Preserve nonmusic handling. Do not keep patching the legacy resolver after John
has asked to replace it. "It just asked again" is failed playback, not success.

For stale/missing WAV handoffs, inspect installed plugin/status FIRST, then
locate the actual versioned repo under `/home/john/projects` rather than assuming
a `/tmp` worktree. Preserve existing WIP and coordinate with a parent worker
before editing a shared `__init__.py`; prefer focused transport/handoff modules
when they own the defect. John's repair authorization is NOT permission to
commit, push, merge, deploy, restart, delete sessions or play audio when those
steps are excluded. Use vertical strict RED→GREEN slices and report exact commands,
failures and final full-suite evidence.

A synchronous callback alone does not prevent stale audio work: a reused Sessions
API transcript can contain old temporary-WAV instructions, especially when a
compressed root retains pending user rows while replies live in child sessions.
Inspect root AND child history before blaming a live busy queue. Read-only replay
of the actual pure message-repair function can prove the merge byte-for-byte.
Isolate structured recorded DJ bundles per request without resetting/deleting
history or rotating ordinary text conversations. Require successful run completion,
not merely assistant text, EOF or `done`, and reject missing audio before transport.
Report the loss of implicit recorded-turn context and the fact that client timeout
does not prove server cancellation. Full diagnosis/TDD recipe:
`references/stale-recording-session-history.md`.

Audio transport is a real boundary: inspect the receiver's actual content-part
parser, not merely the endpoint name. When an API accepts text/images but not
WAV, a shared-filesystem handoff must be synchronous: pass the original WAV
while the callback owns it, install a read-only transcription helper accessible
to the receiving profile, and update that profile's music skill to require
listening BEFORE interpretation or playback. A prompt containing a WAV path
alone does not prove DJ listened. Test file lifetime, DJ-side invocation,
nonmusic bypass, Jev outage and side-effect isolation; then verify a physical
turn. Never call a green router unit test a live fix.

John's explicit follow-up policy is a HARD 60-second window anchored to the
initiating `hey Jarvis` detection, not inactivity or the last reply. Do not
require a wake word for every turn within that window. Replies, ordinary
speech and follow-up captures never extend the deadline; a fresh wake starts a
new window. An accepted task may finish after expiry, but its late reply must
not arm general follow-up listening. John separately authorizes ONE short,
answer-only confirmation window after a delayed DJ question finishes speaking;
that answer MUST come from the Echo/Alexa microphone, not Tungsten/Jarvis.
This is a required design exception, not evidence it is implemented. The Alexa
Assist slow path currently delivers via notify.alexa_media: notification speech
alone does not arm Echo skill listening. Inspect the actual skill endpoint and
session response (shouldEndSession/reprompt and yes/no intents) before implementing
native Echo continuation. Do not substitute a Jarvis capture or relax its deadline.
John favors reusing the existing Hermes Assistant skill/forwarding. HA's ordinary
/api/alexa adapter drops native device/session identity, but that does not itself
require a new endpoint for a single bounded confirmation under the EXISTING shared
household conversation trust model. Prefer pending reply → same skill launch →
existing HA launch intent/conditional reprompt → Yes/No on conversation.hermes.
Capture the asking Echo entity with the original query; last_called is best-effort
targeting, not authenticated identity. Document the shared-context limitation and
verify Amazon's Yes/No model entries separately. Full-envelope relay is justified
only if stronger per-Echo/session authentication is actually required, not assumed.
A skill-launch service ACK still does not prove Echo capture; physically test it.

This bounded existing-skill confirmation design also applies to Sportscoach when
John requests coach confirmations. Inspect `eligible_confirmation` profile scope:
a music-only guard excludes coach, and coach may say "confirm X is Y." without
a question mark. Preserve conservative yes/no eligibility rather than accepting
all questions. Cover BOTH fast native answers (reprompt returned directly) and
slow relaunch answers; HA must propagate the reprompt in BOTH HermesIntent and
Launch handlers. Forward original request + specialist question + yes/no to the
saved profile/session, consume once, and never arm again from that answer's result.
Test expiry at equality, stale generations, failed relaunch, no-answer/new-request
cancellation, and open-ended rejection. Keep the budget anchored to actual arming
unless verified speech-completion telemetry exists. Inspect live HA intent YAML:
installed Python helpers alone do not prove Launch/Yes/No/reprompt wiring is enabled.
For the diagnostic sequence, optional-prefix regex trap, fast/slow handler tests,
and complete HA query/Launch wiring, see
`references/specialist-alexa-confirmations.md`.

**Reuse the working Alexa path before redesigning it.** John challenged why a
follow-up should require different forwarding from `open Hermes Assistant`.
Inspect the existing HA launch intent, query handler, reprompt and Yes/No handling
first; do not require a new skill, relay endpoint, Lambda change or exact-device
framework merely because it offers stronger identity metadata. Define the actual
isolation requirement, evaluate the smallest existing-route solution, and explain
any verified gap before widening scope. Missing identity in an adapter is a
limitation of that route, not by itself proof that the user's household workflow
requires an endpoint migration. Do not present an untested simplification as a fix.

Inspect accessible live HA configuration and safe response-only replays before
asking John to identify cloud plumbing. A question spoken through a notification
is not native skill dialogue. A native launch reprompt addresses listening after
launch, but does not by itself bridge a late notification into a new session.
Documented skill launches are re-entry candidates, not proof of mic capture.
Check the Alexa interaction model separately; HA YAML does not prove Yes/No
intents exist. Consume one contextual answer, expire/cancel stale state, preserve
normal initial launch behavior, and never fabricate speech-completion timing.
See `references/native-alexa-dialogue-boundaries.md` for the existing-route
assessment, response-only replay, identity trade-offs and full integration gates.
Use vertical strict-TDD slices and reserve tool budget for full hermetic tests,
versioned prospective configuration and review; partial controller green is not
an integrated or physically verified Echo fix.
Do not substitute a Jarvis capture or relax its deadline. Check expiry before/after reply-settle delays,
before follow-up capture and before dispatch; bound capture by remaining time.
Keep this conversation deadline separate from the recorder's silence or
unanswered-follow-up timeout. Use monotonic time for elapsed-time enforcement.
Re-check immediately AFTER a semantic authorization call: a turn valid before
inference may have expired before dispatch. Reject at equality (`now >= deadline`).
Deadline expiry must return to wake acquisition, not stop the engine; this is
not proof that wake detection runs concurrently during capture or replies.

Unsolicited voice work needs two separate protections: source wake-detector
investigation and an addressed-request gate BEFORE HA side effects, domain
routing or agent launch. A logged `hey_jarvis` event is a claimed detection,
not proof the user spoke it. `nonmusic` is not authorization to send ordinary
conversation to the general agent; artist-catalog hints are not evidence of a
music request. Ordinary conversation/noise/uncertain request intent should end
silently without work, speech or follow-up. Preserve legitimate contextual
clarification answers inside the bounded window AND clear new addressed requests
that change the subject; an outstanding question must not force every following
request to answer it. Use contextual judgment only with both nonempty string
context fields from an authorized, unexpired turn. Live-test short answers such
as Paris/Yes/artist names as well as a new command during an unrelated question.
A request-only proposition can reject real answers even when its criteria mention
context; ask the contextual relation explicitly without weakening all thresholds.
Preserve the unaffected no-context prompt while repairing context. Repeat positive,
incident, unrelated-conversation and partial-context probes on the FINAL prompt,
without capture, playback or dispatch. Mocked SDK green is not semantic validation.
See `references/contextual-authorization-probes.md` for the probe recipe.
Do not substitute a fresh-wake-every-turn policy or blindly raise source thresholds.

When a live turn ends with `not_addressed_request`, distinguish STT confidence
from the gate's raw Jev Noul. A denial alone does not prove a low model score:
credential/API failures, budget expiry and an occupied authorization worker can
also deny. Replay the exact installed gate read-only, capture real raw judgments,
and contrast explicit versus implicit addressee wording before blaming capture
or lowering thresholds. Fresh replay scores are not historical scores. Supply
genuine wake/follow-up provenance when evaluating prompt alternatives, without
treating a wake as blanket authorization. Explicit Choice options are a candidate
design to test, not an automatically superior or already deployed fix. See
`references/addressed-request-gate-diagnosis.md` for the isolated SDK interception
recipe, observed contrasts and Noul/Choice evaluation boundaries.

Bound authorization by elapsed wall time, not just SDK/HTTP read timeout. A
trickling response may keep an I/O timeout alive and wedge a synchronous mic loop.
An intent-only daemon worker with one shared in-flight slot can let the caller
fail closed at its budget while preventing unbounded worker creation. Cap the
budget by remaining follow-up lifetime; never reuse a late result or let that
worker dispatch tasks. Retain the post-judgment expiry check. A permanently stuck
worker intentionally denies subsequent requests rather than accumulating threads.
See `references/voice-authorization-wall-clock.md` for reproduction and tests.

Trace false wake → captured conversation → routing → reply → follow-up arming
as distinct boundaries. See
`references/unsolicited-voice-and-followup-window.md` for evidence and the safe
regression matrix. These are required behaviors, not a claim of tested,
deployed or physically verified implementation.

Tests must not unexpectedly speak, play music, switch channels, or write test
turns into production voice logs. A green suite and an accepted HA API call do
not prove that the physical voice request worked. Report safe clarification as
safe failure when the user expected playback—not as success.

## Jev music gate and DJ handoff (current voice target)

Load `typesafe-ai` and read current SDK/docs. Code owns routing and file
lifetime; Jev supplies one bounded music-related yes/no judgment over the
available transcript. It does NOT pick playback vs discussion, artists, songs,
or commands for the router. On music, give DJ the original audio as accessible
data and let DJ independently transcribe and handle it. On nonmusic, retain the
normal HA/general-agent path. On Jev outage, fail closed, not to raw playback.
The ruling principle is DOMAIN confidence ≠ IDENTITY confidence: route on
music-domain certainty even when the artist is garbled; never gate on resolving
the exact name first, and never read a garbled-artist signal as nonmusic.

The RECORDED-TURN seam is `plugins/voice_stack/music_handoff.decide(...)`, not
the legacy `_jev_music_gate` 2-tuple.

NOTE — the HA-assist / Alexa TEXT relay is a SEPARATE routing boundary from the
recorded-WAV path. It does NOT go through `music_handoff` or `_jev_music_gate`.
Historically it picked its target with `_voice_profile_for(text)` — a plain
regex that only ever returned `sportscoach` for running-data keywords, else
`None` (general agent), so music over Alexa never reached DJ. The assist-relay
router replaces that: `_handle_assist_query_with_llm` now calls
`_route_assist_profile(text)` — cheap regex fast-path for running data →
sportscoach, then ONE Jev `Choice` over {sportscoach, music, neither} with a
confidence floor (~0.6). Ambiguity, missing key, or Jev outage fails closed to
the general agent. Forwarding only — no DB, no playback, no interpretation; the
specialist agent owns the answer. When "music over Alexa didn't route to DJ" or
"assist relay didn't fall back" is reported, inspect this text-relay seam and the
profile its gateway targets, NOT the wake-word/recorded path. The route profiles
→ api_server ports live in `sessions_api.py` (sportscoach=8643, music=8644).
The selected profile receives the `alexa_hermes` turn; do not assume every HA
Assist turn lands in sportscoach. The RECORDED-WAV `music_handoff` seam (not the
Assist text relay) is layered: confident music/nonmusic skips DB; the ambiguous
band collects bounded DuckDB hints and re-judges the SAME hypotheses. Its
0.8/0.2/0.5 thresholds are provisional. Full contract:
`references/music-handoff-routing.md`.
Check the capture/STT floor FIRST on a failed live turn. A wake and recorded
WAV can still be discarded by the initial STT confidence gate before Jev or DJ
runs. Reconcile the most recent `wake → record → heard/discarded → route` events
against the actual retained WAV before diagnosing DuckDB, Jev, or DJ. If
`discarded`, say plainly that the bridge was never invoked; do not call it a
DJ/playback failure. Re-decode the retained WAV read-only without answer-biased
prompts and inspect whether any hypothesis carries credible music evidence.
Jev judging a completely unrelated transcript cannot magically recover the
spoken artist, and DuckDB candidate lookup cannot make a missing identity
acoustically true. Preserve the ordinary confidence floor for non-opted-in
callers. For a recorded wake turn that would otherwise be discarded, an
explicitly opted-in path can run ONE artist-agnostic, read-only re-listen while
the WAV still exists; use that hypothesis solely for Jev's music/not-music
gate, then give DJ the ORIGINAL WAV on a music verdict. Empty/error/nonmusic
re-decodes fail closed rather than passing gibberish to HA or DJ. This is not
permission to lower the floor globally or assume a second decode is correct.
The router's job is the bridge only; DJ already owns how to trigger songs.

Normalize event timestamps to the user's local timezone before naming a turn:
UTC 20:55 is CEST 22:55, and reporting the former without a zone made the
user think we inspected the wrong request. On repeated physical failures, lead
with the observed wake → record → discard/gate → DJ boundary and the concrete
next action. Do not recycle a green pytest count as proof of audible playback.
Separate unit tests, read-only replay, installed-code readiness, real DJ
invocation and physical playback. See `references/dj-recording-handoff.md`
for the concrete pre-routing discard and replay pattern.

The remaining artist-repair material below documents a LEGACY pipeline and
is useful only when maintaining historical callers or migrating them away;
its decision tree is NOT the target architecture for recorded voice turns.

Genre/year/decade must not query artist candidates merely because STT is weak.
Artist identities can use the artist index. Fresh releases require online
metadata. Named songs require an exact normalized title and supplied artist.
Preserve latest, top, genre, era and relationship constraints; never silently
replace a constrained request with general artist radio.

Catalog result order is not automatically popularity. Define a documented
ranking/recommendation/provider policy for top requests and describe it honestly.
Do not rewrite `Say something by ARTIST` to `top song` just because it occurred
in one failed recording. Let the semantic route judge the observed request.

When migrating legacy music tests onto the seam after a refactor
(`resolve() -> select_route() -> execute()`), see
`references/jev-first-test-migration.md`: get `execute()` running for real by
stubbing `select_route` on the music module or passing a `route=` dict; probe
actual operation output before editing assertions; and always stub the
unconditional `_jev_music_gate` in channel/device isolation tests.

Detailed examples, official source links and verification matrix:
`references/jev-first-routing-and-verification.md`.

## Legacy artist candidate retrieval (not recorded-voice router work)

The existing environment uses Postgres authority (`palladium.music.artist_names`)
and a native DuckDB read replica. Discover actual configuration rather than
assuming stored row counts or benchmark timings remain current. See
`references/artist-db.md` for schema, indexing, queries and fallbacks.

- Split primary and featured/coordinated artist slots. Query each independently
  with a reserved candidate budget so the first slot cannot starve the second.
- Fold the owner's listening vocabulary into the bounded pool, with provenance
  and room reserved for dynamic matches. Prior familiarity is not acoustic proof.
- Distinguish candidate-generation failure (correct name absent), selection
  failure (correct name offered but wrong choice), and honest uncertainty.
  Inspect exact state and candidates before adjusting prompts or thresholds.
- Use bounded Jev selection with no-match; copy the selected grounded value.
  For a per-slot decision, clearly scope that slot's evidence so an already-clear
  sibling artist cannot hijack the answer. Whole-request relation checks may
  legitimately need both slots; keep their roles explicit.
- Validate every required artist. Do not use the easiest recovered name as an
  anchor that silently replaces another participant. Do not research a random
  song from unresolved collaboration text.
- Keep established conservative identity gates until evaluated changes are
  explicitly approved. Do not lower a gate simply to make a demo pass.

DB engineering pitfalls: PostgreSQL COPY text requires backslash escaping;
prefer CSV where practical. Notability-filtered trigram indexes can make fuzzy
queries efficient. Phonetic matching needs complementary spelling/popularity
signals; DuckDB phonetic codes may be precomputed. Set absolute DuckDB temp,
extension and home paths and guard shared read-only connections appropriately.

### The confident-garble trap (recovery AFTER a missed exact resolve)

A Whisper transcript can be 10/10 confident and still be PHYSICALLY wrong
("Bill McCartney" for "Dolly Parton"). Confidence is not correctness. The legacy
repair path `_repair_artist` is gated on `confidence < STT_REPAIR_CONFIDENCE_FLOOR`
(0.5), so a high-confidence garble NEVER reaches it — it returns the text
untouched, the exact catalog resolve misses, and the request falls straight to
CLARIFY. That is the common "it just asked me to repeat" loop, and it is NOT a
mic/wake problem.

Historical workaround only: `_artist_db_fallback(artist, confidence)` was
unit-tested on a mocked candidate but did NOT make the actual Dolly Parton
voice request work. Do not present it as a proven fix or extend it into the
new recorded-voice path. Consult `references/confident-garble-recovery.md`
only when maintaining legacy text-based callers.

Two ordering traps defeated this fallback if not handled:

1. Vocab file-order starvation. `_repair_candidates` gives the curated
   listening vocabulary a budget of `limit-4` seats consumed in FILE ORDER from
   artist-vocabulary.txt. An artist near the end of the file (Dolly at line 18)
   is starved out even though she is the intended answer. A recovery fallback
   must offer the FULL vocabulary (no per-file-order quota) so the owner's real
   artists can never be starved.
2. Popularity ties swallow the pool. "order by popularity desc" on the DuckDB
   artist index does NOT reliably surface a specific famous artist: 8,307 rows
   tie at popularity=1000, so a bounded top-N is dominated by fame tie-breaks and
   a famous-but-fame-4 artist (Dolly, ranked ~565th) is unreachable. Global
   popularity rank is not a working recovery key. The owner's LISTENING
   VOCABULARY is the reliable cross-garble signal — it contains the real artist.

`_artist_db_fallback` must fail safe: on TypeSafeUnavailable (Jev down) return
None → clarify, NOT re-raise. Otherwise a genuinely unknown artist ("Nobody
Real") surfaces as "TypeSafe API unavailable" instead of a clean clarification.
Best-effort recovery that cannot distinguish garble from unknown should degrade
to asking again — never worse than the prior behaviour, and never a fabricated
substitution.

## Audio evidence and re-decode

Keep the WAV through routing and finalize it in success and exception paths.
Preserve pass one unchanged. Where the selected branch needs an artist repair,
a small dynamic candidate-assisted re-decode can help. `initial_prompt` proved
stronger than hotwords alone in prior experiments, but its bias can also produce
confidently wrong words. Avoid broad name dumps or hindsight answer injection.

Two decodes of the SAME WAV are not independent evidence. Agreement is useful
corroboration, not permission to override all uncertainty. A DB-confirmed name
exists; that alone does not prove the user spoke it. Keep request structure,
required identities and uncertainty together rather than rewriting one slot and
reclassifying an artificially certain sentence.

If a required re-decode raises, returns invalid data or empty text, do not
quietly proceed from the degraded hypothesis. Normalize invalid/nonfinite or
out-of-range confidence to no confidence before comparisons. STT heuristic
scores and Jev Choice confidence are different signals, neither certainty of
correctness. Validate thresholds on real cases.

A low-confidence discard proves only that the turn did not reach routing. It
can reflect capture, acoustics, decoding, or gating; it does not establish the
root cause. Healthy RMS/peak does not establish intelligible speech. Contradictory
ASR text does not prove that the user was absent or TV was speaking.

### Capture and wake timing

Treat capture, wake detection and playback as separate boundaries. Measure the
physical source on its owning host before amplifying guest noise. Gain scales
noise too; inspect clipping, frequency distribution and spoken/quiet samples.
Use `remote-vm-access` for host/guest audio routing. Prior measurements and
conditioning experiments are in `references/audio-gain-diagnosis.md`.

Wake detection is SPLIT across hosts: the mic/wake model run on the Tungsten
satellite (192.168.86.77), which notifies the Palladium wake-bridge
(10500/unix sock). If "hey jarvis" stops waking after a gateway restart, do NOT
assume the restart caused it — normalize timestamps across the UTC vs +02:00
hosts and check whether the satellite last DETECTED before or after your action.
Diagnosis recipes and the timezone trap: `references/wake-chain-diagnosis.md`.

Diagnostic trap — do NOT chase a mic wedge from stale log mtimes. Two separate
confounders, both seen live: (1) the voice pipeline can run under a DIFFERENT
profile/gateway unit than the one whose `voice_events.jsonl` looks old — the
default-profile events file can go silent while `hermes-gateway-music` (or
another gateway) owns the recent turns, so an old mtime does NOT mean the mic
stalled. (2) Palladium's system clock can ride ~12h skewed vs Tungsten's CEST,
so a bridge journal entry stamped `00:18` can be a RECENT 02:18 CEST wake, not
an hours-old one. When the user reports "I just spoke and it didn't work,"
RECONCILE THE ACTUAL TURN FIRST, don't theorize a wedge: for the last few
minutes compare (a) satellite `wyoming_wake_onnx` / `wake_listener:Detected`
journal entries against (b) the bridge's `Detection from satellite` lines, and
resolve which process currently holds `voice_events.jsonl` open
(`ls -l /proc/*/fd/* | grep voice_events`). ONLY then decide whether the mic
even woke. A clean wake + recorded audio + low-confidence artist garble that
falls to "I didn't catch that clearly. Could you repeat the music request?" is
an ARTIST-RECOGNITION failure (pass-1 mishear / re-decode not recovering the
name), NOT a mic/wedge problem — route it down the Jev/artist-repair path, and
do not touch wake timing. This exact misdiagnosis cost a session: a stale-events
red herring pointed at the mic while the user's live complaint was a Dolly
Parton artist-mishear the pipeline punted to clarification.

HA accepting an Alexa cue does not establish when it became audible. Log actual
capture start/end and cue events, and obtain physical evidence. Speech beginning
late in a WAV does not prove truncation or cue delay. A fixed pre-capture sleep
can miss early speech; the historical 2.5-second settle is an unproven workaround,
not a universally correct fix. Do not persist timing hypotheses as established
root causes. Wake thresholds need representative real-wake AND ambient evidence;
a historical high score is not a guarantee of current sensitivity.

### HA playlist discovery without dispatch

For an HA voice request that finds a playlist but never plays it, inspect DJ's
actual tool transcript before touching transport or credentials. John's correction:
playlist repair starts with DJ's skill-owned research workflow, not an infrastructure
detour. Require current-request online search → opened live Apple Music page →
exact title/curator/ID/storefront/track evidence → selection → dispatch. Do not
reuse an already-failed broad-recommendation title merely because its public page
exists. Check what the skill already requires and what the actual turn did before
claiming missing lookup caused failure. A fresh read-only DJ probe verifies research
behavior, not Alexa name resolution or physical playback. Inspect the probe's real
tool trace, not just its self-report. If the failed live turn already searched and
opened the correct page, acknowledge that the research gate worked; do not keep
adding skill prose or claim lookup alone fixes downstream selection. Preserve
installed-only incident guidance when installing a scoped source-owned skill
correction. Keep workflow recovery, readiness recovery, and playback selection
as separate acceptance gates.

John requires exclusive Apple Music/Alexa dispatch for ALL DJ song/playlist
starts, including text channels. A skill-only prohibition can be ignored: trace
the exact tool, target and receipt before blaming Apple Music. Generic HA
`success: true` with `affected_entities: []` is not a supported dispatch receipt.
An entity name such as Office does not prove its integration type; inspect live
attributes/registry rather than asserting it is non-Alexa. Keep the supported
`ha_conversation.py --script play_alexa_media` transport and enforce the DJ
agent entry point through a music-profile native plugin/tool and public pre-tool
hooks; do not monkey-patch Hermes core or pretend shell-pattern checks form an
adversarial sandbox. Require the music skill, allowlisted Echo, approved command
form, and positive parsed dispatcher result; preserve unverified audibility.
Review hook session/turn propagation, manifest discovery and every channel's
exposed toolsets, not just helper tests. The ordinary registry handler receives
session_id but not turn_id; enforce SESSION-scoped skill readiness (a `sessions` set keyed by session_id, NOT a per-turn `turns` set — the per-turn coupling silently dropped playback) in the public
pre-tool hook, using the host-owned turn_id. Test real skill loading through
model_tools, transition to a new turn, and reload to regain permission. Compression
can copy a successful skill-load result into a new internal session without
carrying its in-memory readiness. Compare lineage and identical copied tool-call
IDs before blaming stale code or restarting. For this explicit pre-transport
readiness denial only, reload the FULL skill without `file_path` in the current
session and retry the current authorized, verified command once. Never replay a
historical request, retry an accepted/ambiguous dispatch, or bypass another guard.
Test with the real host and mocked transport: new-session denial sends nothing;
a real full reload restores access. See `references/playlist-research-and-dispatch.md`.
Native plugin.yaml discovery is mandatory; manually constructing a manifest hides
missing packaging. Bind dispatched lifecycle writes to the same request key and
successful receipt in the current turn; a failed retry invalidates old receipts.
Validate receipt target/command/acceptance_kind and reject error-bearing output.
The underlying HA service can validly return [] for asynchronous Alexa custom
commands: that is accepted-unverified, not playing. Reject malformed/error bodies
and malformed nonempty State lists without killing legitimate [] acknowledgments.
For isolated recording transcripts, mint unique session TITLES as well as IDs:
Hermes rejects duplicate titles. Verify with its real temporary SessionDB, not
only a fake session-create HTTP response. Keep ordinary text/native Alexa
confirmation sessions stable and document recorded clarification-context limits.
Reject alternate playback tools and attempted terminal/HTTP bypasses. False dispatched lifecycle records need a
same-request failed correction, never a new preference or fabricated success.
After authorized DJ-only restart, verify new PID, installed plugin discovery,
actual model-visible tool and blocked generic call without real playback. A turn ending
with only search/browser tools and “I found…” has no playback attempt. DJ's
canonical skill is in `music-preferences.workspace/music-preferences/skills/music-domain/SKILL.md`,
with an installed copy under the music profile; preserve installed-only helpers
when applying scoped changes. Its HA listening-recommendation contract treats
“find a playlist” / mood or activity recommendations as choose-and-dispatch by
John's preference, while explicit find-only/do-not-play and informational questions
remain read-only. Verified named playlists use `Play the playlist TITLE on Apple Music`
through the existing `ha_conversation.py --script play_alexa_media` helper.
Do not force a verified playlist through a song-only resolver or call browser
Preview Echo playback. Resolution is not dispatch; HA acceptance is not audibility.

For repeated wrong named-playlist selection, inspect the installed AMP custom
branch and the exact manifest-pinned AlexaPy source, not merely current upstream.
The custom TextCommand route is natural-language resolution, not an Apple catalog
ID operation. Replay fully inspected command-construction methods only with fake
accounts/devices and a capture-only transport to distinguish local rewriting from
provider resolution without speaker tests. In AlexaPy 1.40.0, `run_custom` accepts
but drops `customer_id` before `send_sequence`; establish device/login/link-owner
mismatch read-only before attributing an incident to that upstream defect. A
station label is evidence for a hypothesis, not proof of default fallback. Compare
full public playlist track counts before using absent-track evidence, and separate
public storefront availability from linked-account entitlement. Expanded Amazon
activity requires an authenticated view; name that access boundary rather than
inventing a handler. Preserve working telemetry and never turn another green
verification test into a claimed selection fix. Approval-gated read-only log
inspection must remain pending, not be retried in disguised form.

If research and readiness succeeded but named-playlist selection still fails,
inspect whether the existing helper sends generic `custom` text or a supported
provider-bound music query. A scoped, approved trial can bind `APPLE_MUSIC` and
`playlist TITLE` inside the SAME guarded helper/HA endpoint, leaving all other
media kinds unchanged. This is a falsifiable alternative, not a proven cure or
catalog-ID binding. Preserve original-command receipts, conservative correlation,
one dispatch, no fallback, rollback, and user-owned physical testing. Verify the
installed helper with mocked transport; retain the unresolved audible gate. See
`references/playlist-research-and-dispatch.md` for source semantics and tests.

Verify the updated installed skill with a fresh, explicitly read-only real-DJ
workflow-plan probe and contrast find-only wording. Assert its tool trace contains
only skill reads, not HA or memory writes. Such a probe verifies current instructions
and intended command, not actual playback; physical verification requires a new
user-authorized turn. Skill-text tests are contract coverage, not executable
playback coverage. No gateway restart is needed merely to load changed skill text.

### "Found the song but nothing played" — trace the actual boundary

Do NOT infer a missing search credential just because DJ found a song but nothing
played. That was one historical failure, not a general rule. Apple's iTunes
Search API (no search key) and `web_search` are separate retrieval paths; finding
a title says nothing about whether playback was attempted. Reconcile ONE turn
across the HA-assist `heard` event, Jev route, DJ's Sessions API transcript and
tool result, `play_alexa_media` target, HA logbook/history, and John's physical
report. A `{"ok": true}` from HA `media_player.play_media` proves service acceptance,
NOT that Apple Music started. Never announce "playing" on that basis; when John
reports silence, treat playback as failed even if a history row says `dispatched`.

The HA Assist slow path can produce conflicting speech WITHOUT two inbound
requests. Alexa natively speaks the immediate WebSocket ACK; an HA automation
triggered by `hermes_assist_response` may also TTS that ACK on a hardcoded Echo.
Later Hermes's slow-delivery callback speaks the final answer, while DJ may
send a custom play command to yet another fixed Echo. Count `heard` events
before calling it duplicate routing. Read the automation's live config and
logbook trigger, inspect the agent's exact tool target/result, and normalize
UTC timestamps to the user's local time. See
`references/ha-assist-dual-speech-and-playback.md` for the read-only trace.

Alexa Assist concurrency trap: an executor can hide queued work, and a generic
slow ACK does not distinguish acceptance from busy admission. Correlate `heard`,
`agent_run`, `reply`, and completion timestamps before blaming overlap. The later
launch inspected here arrived AFTER DJ finished; provider failure/fallback delayed
it. That is not evidence of an overlapping busy incident.

John expects immediate truthful spoken feedback when another request cannot be
accepted while busy—not a silent queue or misleading `On it` ACK. Define guard
scope (shared Alexa lane versus per-profile/per-device); do not disable unrelated
parallel work. Distinguish native LaunchRequest from ordinary query text `open
Hermes assistant`: a guard after the launch branch does not cover native launches.

Test real overlapping handler calls with mocked routing, agents, HA, speech and
event output, not merely static strings or a manually held lock. Include fast and
slow completion, routing/submission failure, worker exceptions, cancellation after
submission, and delayed-delivery re-entry. Cancelling a shielded wait must not
release admission while its underlying worker still runs. Release ownership once,
and define whether it spans worker completion or final delivery/confirmation
setup; starting a delivery thread is not proof pending-state transitions finished.
Rejected busy requests must not erase the previous pending confirmation.

A held-lock unit test proves only that branch, not native Echo busy speech.
Report repo tests, installed-file equality, loaded process and physical evidence
separately. After self-restart interruption, inspect PID/health/file state before
claiming reload success or retrying an ambiguous restart; session restoration
alone is not new-process verification.

### Label-only Jev reply semantics vs transport truth

John wants Jev to LABEL spoken HA-assist replies, not rewrite, suppress, or
route them. Keep the generated quick ACK provenance-labeled in code; use one
bounded Jev Choice for semantic classes such as acknowledgment, music content,
playback claim, or other, with `unknown` on ambiguity/outage. Run optional
labeling off the response-critical path and preserve the original speech even
if inference or its background queue fails. A spoken "playing" is a CLAIM,
not evidence of audible playback. Label the structured HA service result
separately in code as accepted-but-unverified or failed; do not ask Jev to infer
transport status from prose. Keep the duplicate HA TTS automation a separate
control problem: inspect its live trigger/target and disable or change it only
within authorization, then verify state. Do not silently restart a profile
gateway to activate new labeling code: a timed-out restart question is not
consent. Distinguish code tested/committed from installed, restarted, and
physically verified behavior.

Two distinct credential bugs can also occur:

1. Profile gateways do NOT inherit `~/.hermes/.env` — each profile needs its OWN
   functional keys (BRAVE, HASS_TOKEN/URL, OPENROUTER, GLM, KIMI, SPOTIFY). A key
   only in root `.env` reads `<KEY> is not set` inside coder/music/sportscoach.
   Reconcile per profile, never share bot tokens (DISCORD_/TELEGRAM_).
2. `music._load_api_key()` reads `$HERMES_HOME/secrets/typesafe.env`, but profile
   gateways run `HERMES_HOME=/home/john/.hermes/profiles/<name>` → Jev is SILENTLY
   dead for all three profile agents (falls to the "TypeSafe API (Jev) unavailable"
   string). Unit tests miss it (they stub `_load_api_key`). RESOLVED by making
   `_load_api_key()` fall back to the root `~/.hermes/secrets/typesafe.env` (single
   source again, no per-profile `.env` copies) — precedence: env var → profile-local
   → root. Live read-only probe exists; test technique for the conftest-stubbed loader
   in the reference.

Full diagnosis, the env-key table, the live probe one-liner, and the
`hard_stop_enabled` loop-burn remediation:
`references/profile-env-and-typesafe-secrets.md`.

Follow-up context belongs to the current conversation with a bounded deadline.
Clear it on new wake, expiry, cancellation/completion or subject change. Never
keep a global sticky artist. Wake detection remains enabled after follow-up ends.

### Wake cue / chime dispatch (audible feedback missing)

Wake FIRING and RECORDING do not prove the acknowledgement chime was heard.
The chime has its own boundary: `_play_wake_beep_blocking()` ->
`play_text_alexa()` -> HA `notify/alexa_media`. Check process credentials,
the systemd unit's EnvironmentFile, and whether `play_text_alexa` reads the
shared `~/.hermes/.env` when environment variables are absent. Older versions
lacked that dotenv fallback even when `ha_conversation.py` had it; newer
installations may already include the fix. Trace actual chime events and avoid
assuming a gateway restart broke the wake detector. Diagnostic history:
`references/chime-dispatch.md`.

## Verification and safe execution

1. Inspect current source, live config and exact turn provenance. If using a log
   baseline, include a wake immediately before it when the user spoke during
   setup. Do not mistake pytest fixtures or an old session title for live speech.
2. BEFORE tests, isolate HA conversation, live-channel lookup, Alexa/TTS,
   microphone and network side effects; redirect event/cache output to temporary
   paths. Mocking only one HA function is insufficient.
3. Add tests for decision-before-retrieval ordering, forbidden wrong-source
   queries, constraint preservation, malformed/outage responses, candidate
   identity validation, follow-up scope/expiry and no raw-dispatch bypass.
   For a new fail-closed gate, audit legacy test fixtures FIRST: intentionally
   absent credentials now deny synthetic requests. Explicitly fake authorization
   in unrelated timing/routing tests; keep dedicated gate tests on real gate
   code with a fake SDK/transport. Never globally authorize all tests or restore
   live credentials merely to get green. Run the affected existing regressions
   after each vertical RED→GREEN slice rather than deferring integration until
   the end. Preserve command output and exit status for RED and GREEN; reserve
   execution budget for the canonical full suite and final diff review. Targeted
   green is not completion, and fake Jev verdicts do not validate semantics.
   For tests-only completion work, preserve existing production/WIP files and
   obey explicit no-commit/no-push/no-deploy/no-restart scope. Use a named,
   opt-in authorization fixture on the specific unrelated legacy tests—not an
   autouse fixture or the shared harness used by new authorization regressions.
   A synthetic armed follow-up must include a future monotonic deadline and
   pending question context, not just `_follow_up_pending=True`. Exercise new
   reset/fixed-deadline/short-answer regressions through real gate code with a
   fake SDK. Force the cue output mode explicitly in cue tests so inherited
   Alexa configuration cannot change the branch under test. The extended
   test/isolation checklist and fixture-integration recipe live in
   `references/unsolicited-voice-and-followup-window.md`.
4. Run actual read-only Jev probes. Preserve input state, choices, relevant
   probabilities/confidences, selected spans and planned retrieval in sanitized
   artifacts. Unit tests with mocked decisions cannot validate Jev semantics.
5. Replay retained WAVs without dispatch. Do not use the user's later correction
   as a hidden answer prompt. Failures warrant bounded investigation, not endless
   prompt permutations or immediate physical-setting changes.
6. Run direct canonical `pytest -q -o 'addopts=' tests/` with exit status intact.
   For a stale verification notice, one fresh unpiped run provides current
   evidence. Avoid repeated loops and unsupported claims about tracker internals.
7. Deploy only within authorization, verify byte-identical source and loaded
   configuration, then perform controlled physical testing. Manual plugin copies
   and a running service are deployment evidence, not audible playback evidence.

## Failed retests require repair progress, not status narration

When John asks what is being done after a failed physical retest, advance the
investigation with real tool evidence in that turn. Repeated explanations that
there is no proven fix, hypothetical next-step lists and requests for already-
granted approval do not constitute repair progress. Lead with newly verified
findings or a specific actionable blocker, not another apology/status cycle.
A diagnostics-only patch is not the requested selection repair; keep the
original acceptance criterion open rather than treating truthful failure
reporting as task completion.

Record trial activation and the failed retest in the shared task handoff, not
only the current chat. Earlier source-only reports can become stale. Reconcile
latest authorization, installed hashes and actual tool receipts before telling
another agent that nothing was deployed. John's description of default Apple
Music starting is an audible symptom, not proof of provider fallback internals.
Do not respond with another blind playlist-name variation.

Inspect the actual HA integration version, live command handler and relevant
logs before proposing an upstream upgrade. A manifest dependency pin is not
proof of the loaded library version. An HTTP/2 read failure may explain missing
telemetry but does not establish wrong-selection causality; an old version or
a newer release is not itself a demonstrated fix. See
`references/named-playlist-default-playback.md` for the investigation ladder.

## Repair ownership, approvals and test-readiness notifications

John's “proceed and let me know when fixed” requires a genuinely executing owner
or an immediately surfaced actionable blocker—not a task comment followed by
silence. Before reporting that repair is active, verify board state, current run,
worker liveness and the session belonging to THAT run. A historical session ID,
queued card, notification subscription or added evidence is not a resumed worker.
After an authorized continuation, perform the supported resume/dispatch transition
and verify it; do not silently relaunch unrelated queued work.

Carry granted permissions into each worker's actual starting context and check
that they were consumed. A comment appended after a worker stops does not restart
it. Distinguish missing consent from missing authenticated evidence and from a
tool-policy denial. Never ask John to grant the same read-only approval again;
use the supported approval path for the exact denial without disguising it. If
Amazon activity needs a signed-in view, request the single failed request's
expanded transcript/response/resolved item, with identifiers cropped—not passwords,
new playback or another generic permission question.

Keep one owner on the unresolved acceptance criterion. Do not allow reviewers to
inherit the parent's Kanban lifecycle authority or block/complete its repair task.
Avoid auto-decomposition loops that repeat completed telemetry/catalog/guard audits
while the decisive external evidence is missing. A legitimate blocker should
produce the smallest user action immediately, not another cohort of workers.
When John says “too much time,” inspect live work and approvals first, stop
redundant audits and report the exact blocker concisely; no apology/status cycle
or invented fix ETA. Estimate a bounded next decision only when evidence supports
it, and state whether any work is actually running.

For “tell me when to try,” subscribe the verified originating chat/topic and make
READY FOR USER PLAYLIST TEST a specific handoff: a selection-relevant correction,
required activation approved and verified, and one user-owned test with expected
observable outcome. Terminal task notifications are not a readiness signal by
themselves. Reconcile stopped/blocked/triage/redecomposed states before claiming
continued progress. No unsolicited playback or merge follows from notification
permission. See `references/repair-handoff-and-readiness.md`.

## Pre-merge user trials and independent telemetry

When John explicitly approves testing so he can request a NEW playlist before
merging, prepare the scoped reviewed trial, preserve rollback and let him initiate
the new request. This is not merge approval or permission to replay historical
requests or launch unsolicited audio. Do not ask again for the same approval.

Inspect the actual loader before restarting anything. DJ may spawn
`ha_conversation.py` fresh per dispatch, importing the verifier in that subprocess.
For that verified boundary, an installed verifier update needs no gateway restart;
in-process plugin changes still require scoped activation. Verify the installed
caller, interpreter and import rather than assuming repository code is live.

Do not weaken the clean-main release installer to accept a dirty checkout. An
explicitly authorized pre-merge trial needs its own narrow installation record:
validate the installed baseline against the deployment manifest, reject unexpected
drift, back up overwritten files, record authorization and source/target hashes,
atomically replace only reviewed files and verify equality. Keep the release
manifest honest; record intentional trial drift separately and reconcile it at
rollback or the later approved release. Never copy an entire dirty plugin or
silently include an unrelated guard follow-up. Honor any stronger current source
policy or tool denial rather than treating this procedure as blanket permission.

Fresh Alexa history or HA `last_updated` does not refresh independent media
telemetry. Distinguish stale/invalid media timestamps, command observed/no media
change, explicit correlated rejection, fresh changed media and physical playback.
An old snapshot at inspection can still be AFTER the original dispatch: compare
actual timezone-aware times. Empty history response is inconclusive; track metadata
does not uniquely identify a playlist. Preserve bounded polling and no automatic
replay. John's audible report outranks conflicting stale telemetry. A diagnostics
repair must not be announced as fixing Amazon's playlist selection.

See `references/pre-merge-playback-trials.md` for the verification and regression
matrix.

## Downstream integration updates and user-owned acceptance tests

When John authorizes an integration update and required HA restart but selects
“I’ll initiate playback tests”, preserve that distinction through recovery and
reporting. Do not start music, change account linking/defaults, upgrade HA Core,
or merge Hermes changes under that permission. Ask for the missing permissions
in one scoped decision rather than drip-feeding approval requests.

Back up the complete installed integration, compare it with its exact upstream
release to identify local patches, and check whether the target release preserves
their behavior before replacement. Stage an official versioned release, validate
its manifest/compatibility, verify installed file hashes, then check fresh startup
logs and actual entity availability after the authorized restart. A successful
restart command or manifest pin alone does not prove a healthy loaded integration
or the actual imported dependency version. Keep rollback directories OUTSIDE
`custom_components` so discovery cannot mistake a backup for another integration.

If startup fails during dependency replacement, prioritize restoring service and
inspect the fresh error before another attempt. Reconcile against upstream fixes;
a bounded reapplication after verified recovery can be justified, but do not
blindly loop restarts or manually force conflicting package versions. Separate
old persisted log errors from the latest startup. Cleared stale metadata and an
available Echo prove software recovery, not correct playlist selection. End with
“ready for your test” when John's physical result is still required, not “fixed”.

See `references/alexa-integration-upgrade-verification.md` for the scoped upgrade,
rollback and dependency-transition verification recipe.

## Deployment — the live plugin is NOT the repo copy

The running gateways load the voice stack from `~/.hermes/plugins/voice_stack/` —
a separate installed copy, NOT a symlink to the repo
(`...workspace/<repo>/plugins/voice_stack/`). A green `pytest` suite in the repo
and a pushed branch do NOT mean the change is live; the user "trying" it will
silently run the OLD code unless you deploy. This is the classic
"it didn't play" trap after a refactor: write + test + commit in the repo, then
the physical test exercises the stale installed copy.

Before claiming a fix is testable live, check WHICH copy, in this order:
1. `ls -ld ~/.hermes/plugins/voice_stack` — real dir or symlink? (symlink ⇒ repo
   is live; real dir ⇒ installed copy is authoritative).
2. `grep -n "def resolve" ~/.hermes/plugins/voice_stack/music.py` and check for
   the new seam markers (`select_route`, `execute`, `music_routing.py` present).
   Compare `sha1sum` against the repo file.
3. Identify the owning gateway and the changed file's execution lifetime. Read
   service PID/start time when permitted, but do not assume every installed-file
   change requires service control. A fresh helper subprocess loads its verifier
   on each dispatch; resident routing/plugin changes require scoped activation.
   Use only a currently supported authorized control path, never a PID kill or
   a disguised retry after a lifecycle denial.

Divergence is BIDIRECTIONAL — do not assume the repo is always ahead. Check both
directions: the repo's working tree OR a branch can be ahead of the installed
copy (uncommitted/undeployed WIP), AND the installed copy can be ahead of a
branch (prior session deployed files that were never merged). This session the
live copy LAGGED `main` by one whole missing file (`music_handoff.py` absent) plus
an `__init__.py` still written in the OLD inline-music-gate style. Diagnose with:
`git ls-files plugins/voice_stack/` vs the live dir, and per-file
`cmp <(git show main:<file>) ~/.hermes/plugins/voice_stack/<basename>` — this
catches a staler deployed copy that a repo-side `sha1sum` comparison misses.
To force the installed copy to EXACTLY match a branch, dump the branch file
straight over live: `git show main:plugins/voice_stack/X.py > ~/.hermes/plugins/voice_stack/X.py`
then `cmp` (byte-identical guarantee), rather than hand-copying edited hunks.

Deploy recipe (only after the user authorizes deploy + restart): backup current
installed files, copy the repo `music.py` / `music_routing.py` / `__init__.py`
(and anything else that changed) into `~/.hermes/plugins/voice_stack/`, verify
byte-identical with `cmp`, then `systemctl --user restart` the affected gateway
service(s). Do not restart the coder gateway unless the change is for it. Confirm
the new module imports in the gateway venv before the user re-tests. The wake
bridge (`hermes-wake-bridge.service`) does NOT need a restart for routing changes.
Concrete commands and the full diff/verify flow: `references/jev-first-deployment.md`.

Restart-drain trap: `hermes-gateway` can sit in `deactivating` / `stop-sigterm`
for up to `agent.restart_drain_timeout` (180s) while an in-flight turn winds down
— a `systemctl --user restart` will appear to hang (command times out, `SubState`
reads `stop-sigterm`). This is NOT a stuck service: it self-clears and comes back
`running` under a fresh PID. Do NOT force-kill or `reset-failed` in this window;
poll `systemctl --user show -p SubState` every ~10s until `running`, then verify
the new PID and re-check the log tail for clean adapter reconnect + no traceback.
Cronning/force-restarting during drain is what turns a graceful restart into an
interrupted one.

Dry-run parsing must be identical and case-insensitive across routing and
pipeline code. `TRUE`, `on`, `1`, and `yes` must not leak dispatch. Keep production
mode unchanged during isolated read-only verification unless explicitly authorized.
A successful dispatch may deliberately return a silent-handled result to avoid
interrupting the requested music with a second spoken reply.

Determine callback compatibility before invocation; do not catch an internal
TypeError and invoke the callback again, duplicating side effects. Finalize WAVs
on STT errors and log failed cleanup without exposing sensitive content.

### Native-plugin deployment pitfalls (profile-scoped plugins)

Standalone user plugins (kind: standalone) are **opt-in by default**. The plugin
manifest is discovered and parsed, but the module is NOT loaded unless
`plugins.enabled` lists its name in the gateway's config.yaml:

```yaml
plugins:
  enabled:
    - music_playback
  disabled: []
```

**Never use `hermes config set plugins.enabled "['name']"`** — it writes the value
as a literal string `'[''name'']'` (single-quoted YAML) instead of a proper list.
The gateway silently fails to match the string against plugin names. Always edit
config.yaml directly with Python's `yaml` module:

```python
import yaml; from pathlib import Path
cfg = yaml.safe_load(Path('config.yaml').read_text())
cfg['plugins']['enabled'] = ['music_playback']
Path('config.yaml').write_text(yaml.dump(cfg, default_flow_style=False, allow_unicode=True, sort_keys=False))
```

After enabling, **restart the gateway** for discovery to re-scan. Verify with
`/v1/toolsets` (the toolset count should increase by one and `music_playback_dispatch`
must appear). A running gateway with `plugins.enabled` unchanged since startup
will NOT discover a newly-copied plugin.

The gateway restart guard may block service control from a gateway session.
Respect the exact denial scope. Do not wrap the command in a script, rephrase it,
rename it, or switch tools to evade the guard. Keep activation pending and request
a supported approval path or an externally performed, explicitly scoped restart.
Read-only registration probes do not require a restart.

**Hash-locked deployment**: before touching live installed files, compute SHA-256
hashes of every source file, verify them byte-for-byte after copying, and back up
the overwritten files. See `references/plugin-deployment-verification.md` for the
reusable apply-and-verify script plus the DJ-only restart verifier that
confirms new PID, plugin toolset exposure, and Spotify disabled.

**Profile gateway toolset verification**: after restart, query the profile's
`/v1/toolsets` endpoint with its API key from the profile `.env` (not the root
`.env` or `/proc/<pid>/environ` — the key in `/proc` may differ). Confirm the
plugin's toolset appears, enabled, with the expected tool name, and that
competing toolsets (e.g. spotify) are disabled.

## Consolidating work and reporting

### Playback evidence, activation and closure corrections

John expects approved repair work to advance to verified closure, not repeated
approval questions or restatements of an old blocker. Re-read the latest task
comments, PRs and installed state before saying what remains unresolved; a newer
reporting fix may be distinct from an already merged selection fix. Do not equate
an unidentified job ID with a nearby task, or claim finalization merely because
a reviewer marked the task done. Search the actual job source and available
completed outputs; if identity remains unresolved, finish the verified repair
and distinguish that result from the unclosed identifier.

An unverified command/history match is not proof of playback failure. Preserve
independently fresh changed music observations without upgrading request
attribution or playlist identity. Once John confirms correct audible playback,
acknowledge it rather than requiring another test or automatically replaying.
Exercise installed evidence handling with synthetic clocks and negative cases,
then inspect a real read-only DJ probe's tool trace—not just its answer.

Inspect the caller's execution lifetime before prescribing activation. A changed
verifier imported by a fresh helper subprocess per request can be effective
without a gateway restart; a changed resident plugin is different. Explain this
with installed-path/import evidence, even when a generic installer recommends
restart. A terminal lifecycle denial does not prove a broken controller or an
external-shell-only recovery: inspect the supported user-issued `/restart`
command, drain/supervisor handoff and notification path. Do not synthesize user
commands or evade a guard. Passing controller tests is not operational restart
proof, and renewed approval alone does not remove a runtime restriction.

Detailed regression matrix, activation proof and exact-ID closure procedure:
`references/playback-evidence-and-release-closure.md`.

John expects equivalent listening requests through Telegram and the existing
Alexa/Hermes entry point to share DJ's research, readiness and guarded dispatch
workflow. A Telegram success does not close spoken Alexa acceptance. Verify the
exact transcript through the real classifier without dispatch, trace the chosen
profile to the same helper, and reserve microphone-to-audible proof for his test.
Native Alexa music outside Hermes bypasses DJ; explain that boundary rather than
building another entry point. See `references/playlist-research-and-dispatch.md`
for the cross-entry-point and multi-repository release checklist.

For “commit all related skills and fixes, merge, then restart,” inventory both
source and installed procedural changes, including the shared skill-library owner.
Preserve personal runtime data separately. Required independent reviews must
FINISH and be read before merge; keep their worktrees intact until they finish.
A dispatched review, prior partial review or assigned human reviewer is not a
completed review of the final combined diff. Track installed-source equality,
merged-source release records, restart and new-process health as separate gates.
Report any blocked gate plainly without calling the whole release complete.

John explicitly rejects treating accumulated uncommitted work as a vague reason
to stall. Inspect it: integrate valid behavior and tests, replace obsolete
routing, and remove unused experiments after checking references. Avoid blanket
reset or blind staging. Identify repository, branch and remotes before committing;
use the authorized identity and feature-branch destination. Exclude local runtime
state, credentials and retained personal audio. Use `requesting-code-review` and
GitHub workflow skills for review/commit/push.

State what changed and what evidence proves it. Distinguish unit-test success,
live Jev decisions, deployed code, dispatch acknowledgment and physical playback.
When John explicitly authorizes commit/merge and asks for main running, complete
the verified release chain rather than treating a green feature branch as the
handoff: inspect the authorized remote/identity, review the final diff, commit,
merge/push, checkout synchronized main, deploy from that main, restart only the
owning authorized gateway, and prove installed-file equality plus new-process
health. Do not re-ask the same release permission, bypass failed gates, or turn
repeated status messages into a substitute for completing the release.
A background worker's completion is not proof: inspect its artifact and verify
before claiming implementation, deployment or push. A denied child tool call is
scoped evidence, not proof that all execution paths are unavailable. Respect the
deny; do not disguise retries. Explicit renewed approval can permit a new attempt.
Do not repeatedly launch identical blocked workers or end with promises alone.

Rate-limit stub trap: a subagent summary that ends with an "API call failed after
N retries: HTTP 429" line (or any mid-task tool error) is a strong signal the
worker died BEFORE finishing and left PLACEHOLDER code while still reporting
"status=completed". Signature to detect: functions hard-coded to `return False`
(or `raise NotImplementedError`), unreachable wiring (a helper is defined but the
caller never passes the token/flag that activates it — e.g. a `generation` param
added but `_schedule_slow_delivery` still called without it, so the pending path
is dead), and no matching tests. Do not trust the "completed" label: re-read the
changed files, grep for stub returns/`NotImplemented`, and re-run the full suite
yourself. This session two parallel workers both 429'd and left exactly this
(false-return stubs + unwired `begin`), which only surfaced on a direct re-run.
Finish the real core yourself in-context rather than re-dispatching into the same
rate-limited pool.

## References and reusable tools

- `references/dj-recording-handoff.md`: current music-gate → original-WAV → DJ
  boundary, text-only API/shared-file lifecycle, verification ladder and prior
  mocked-fallback failure. Read this before modifying recorded voice routing.
- `references/music-handoff-routing.md`: recorded-WAV music gate → DJ handoff seam.
- `references/assist-specialist-routing.md`: the HA-assist/Alexa TEXT relay router
  (`_route_assist_profile` / `_jev_route_specialist` Jev Choice over
  {sportscoach, music, neither}), its tests, and the profile→api_server port map
  (sportscoach=8643, music=8644, default=8642).
- `references/jev-first-deployment.md`: deploy the voice stack to the LIVE
  installed copy (`~/.hermes/plugins/voice_stack/`) and restart the owning
  systemd `--user` gateway — repo green ≠ live; diagnose which copy runs.
- `references/jev-first-routing-and-verification.md`: current architecture and
  corrections to earlier genre/top-track/capture patches; requirements, not a
  claim of completed deployment.
- `references/jev-first-test-migration.md`: seam-migration playbook — stub
  `select_route`/pass `route=`, probe-before-assert, executed behavior map, and
  the `_jev_music_gate` isolation pitfall for legacy tests.
- `references/wake-chain-diagnosis.md`: split-host wake chain (Tungsten mic/model
  → Palladium bridge), the UTC vs +02 host timezone trap, and how to prove a
  post-restart "won't wake" is or isn't caused by the gateway restart.
- `references/chime-dispatch.md`: "no chime after gateway restart" — the wake cue
  is its own boundary; `play_text_alexa` silently needs HASS_TOKEN in the process
  env and lacks the dotenv fallback `ha_conversation.py` already has.
- `references/profile-env-and-typesafe-secrets.md`: "found the song but nothing
  played" — profile gateways don't inherit root `.env` (per-profile functional keys),
  the `HERMES_HOME/secrets/typesafe.env` breakdown that silently kills Jev for all
  profile agents, the iTunes-catalog vs web_search two-path split, and the
  `hard_stop_enabled` loop-burn fix. Live read-only probe one-liner included.
- `references/ha-assist-dual-speech-and-playback.md`: trace one Assist turn across
  two audible speakers, distinguish HA acceptance from playback, and implement
  label-only Jev semantics without delaying Alexa or claiming music played.
- `references/alexa-actual-merge-and-playback-chatter.md`: merge the tested
  current voice-stack version to the authorized main without accidentally
  targeting a divergent upstream, and distinguish successful playback followed
  by verbose post-playback agent chatter from confirmation/duplicate-routing bugs.
- `references/artist-db.md`: artist index schema, queries and performance work.
- `references/confident-garble-recovery.md`: high-confidence-garble trap —
  `_artist_db_fallback` wiring, the vocab file-order and popularity-tie
  starvation traps, and the Dolly Parton/"Bill McCartney" case with its seam test.
- `references/evidence-first-planning.md`: historical candidate/evidence planner;
  legacy reference only, NOT a router stage before DJ handoff.
- `references/audio-gain-diagnosis.md`: host/source and conditioning experiments.
- `references/redecode-lab-2026-09.md`: same-WAV prompt experiments and limitations.
- `references/voice-routing-and-capture-2026-09.md`: historical diagnostics;
  superseded recommendations are identified there and by the current contract.
- `scripts/measure_capture.py`: audio statistics, not proof of intelligibility.
- `scripts/dry_redecode.py`, `scripts/sweep_redecode.py`: lab tools; inspect for
  answer-biased candidate sets before reuse; never equate hindsight success with
  production recognition.
- `references/plugin-deployment-verification.md`: hash-locked file deployment,
  DJ gateway restart verifier (health + toolset + spotify check), and the
  gateway service-control guard boundaries (no script-based bypass) pattern.
- `references/playback-guard-and-voice-clarify.md`: playback-substring guard over-reach (blocked skill self-edits), voice-clarify yes/no-only + `clarify`-tool-unavailable on the API path, and `command_allowlist` unblocking for read-only iTunes/Brave/`hermes-music-memory` lookups.
