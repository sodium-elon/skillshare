# Historical voice routing and capture diagnostics

This is a historical evidence note, not current deployment status. For the
corrected design see `jev-first-routing-and-verification.md` and SKILL.md.

## Trace stages

Read wake -> record -> heard/discarded -> optional redecode -> resolver ->
dispatch/reply/spoken. Preserve source, time, process/session and turn identity.
Tests formerly wrote fixture events into the production JSONL, making mixed
logs misleading. Nonzero STT time is a useful heuristic, not definitive source
identity; HA Assist can also be a real user source. Prevent contamination using
isolated test logs rather than permanently ignoring all HA Assist events.

## Genre request

Both decodes of `Play some jazz music from 2026` matched (0.354 and 0.579), but
an artist planner asked for an artist. A narrow regex consensus bypass was
introduced; it is superseded by Jev operation routing before retrieval. Same-WAV
agreement is not independent proof and must not authorize arbitrary raw dispatch.

## Follow-up timeout correction

The erroneous idle timeout disabled the whole pipeline, so `hey Jarvis` stopped
working. Timeout must apply only to follow-up capture/context. After expiry,
return to wake listening, clear pending context, and keep the wake engine enabled.

## Source topology and threshold experiment

Tungsten ran wyoming-wake -> wake-listener -> notify-wake-palladium; Palladium
received notifications through hermes-wake-bridge and hermes-wake-wait. Historical
threshold settings changed from 0.30/0.1 to 0.65/0.35 (wake/VAD). That confirms a
configuration experiment, not proof of reduced false positives or intact recall.
Verify present topology/config and compare physical wake/ambient trials before
reusing values. Never replace source diagnosis with disabling wake indefinitely.

## Silent discard

A wake was followed by an 8-second WAV (RMS 0.0847, peak about 0.69). Live and
replay ASR returned different sentences at 0.112 and 0.080, below the pipeline
0.15 floor. The discard explains silence and proves the request did not reach
the resolver. It does not prove there was only ambient sound or that speech was
missing. State that words could not be recovered reliably by these decodes.

Match retained audio to event timestamp/session, not blindly the newest file.
Check duration, RMS, clipping, speech regions and production decode settings.
Word timestamps attached to hallucinations are not reliable speech ground truth.
No dispatch during replay; no answer supplied later by the user in the prompt.

## Cue timing hypothesis

Alexa API acceptance is not audible cue completion. A speech-energy rise about
3.5 seconds into capture suggested timing investigation but did not establish
latency, truncation, or causality. The fixed 2.5-second sleep added afterward was
not physically proven to solve recognition and could lose early speech. Record
capture start/end and audible cue timing, preserve pre-roll where appropriate,
and measure before introducing delays or extending windows.

## Verification

A direct `pytest -q -o 'addopts=' tests/` invocation produced recognized
verification evidence in this session. Use a fresh unpiped command with exit
status preserved if a notice is stale; don't generalize a one-session tracker
symptom into a claim that module-form pytest is broken, or run repeated loops.
Physical verification remains separate from unit tests and successful dispatch.
