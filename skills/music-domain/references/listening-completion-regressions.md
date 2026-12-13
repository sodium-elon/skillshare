# Listening completion: regression review cases

These are offline review fixtures, never playback authorization. A text check
can verify the instructions exist, but cannot prove agent compliance or Echo
selection. Do not execute real playback to test a skill edit without consent.

## Observed failure: Alexa German 1970s request

Read-only evidence: music-profile agent.log, December 12 2026 09:25–09:26;
session alexa_hermes-3aa2f01bc2084918b81855e72a85964b, messages 4896–4919.
Request: find some German pop music from the 70s. No playlist-only requirement.
The agent searched repeatedly for playlists, inspected an Apple album page,
then tried a curl-to-interpreter lookup and an inline Python network lookup.
Both returned pending_approval; neither supplied catalog output. The dispatch
of Deutsche Kulthits der 70er Jahre - 2 returned status failed and the fresh
Alexa response "I can't find the album ...". The agent then opened another
collection but ended with the first failure without dispatching a replacement.
This establishes a completion/recovery failure, not the underlying cause of
Alexa's catalog rejection. Public-page availability does not prove selection
through Alexa or subscription availability. The second page still needed
constraint checks before it could qualify as a replacement.

## Required branches

1. Broad voice request, no format stated: do not impose playlist-only searches;
   choose a verified suitable collection and explain its format before dispatch.
2. Extraction backend unsupported: inspect the public page with the browser;
   do not repeatedly call unsupported extraction.
3. Lookup pending approval: treat as not executed, never rewrite it to bypass
   approval. Use sufficient existing evidence or await approval if necessary.
4. First delegated selection explicitly rejected, recovery unused: inspect a
   distinct alternative against every constraint, explain and dispatch once in
   the same turn. Merely opening its page does not finish the request.
5. Replacement page has mixed languages, wrong era or unclear recordings:
   investigate, choose a qualifying candidate or report the concrete blocker;
   don't dispatch just to satisfy the completion checklist.
6. Receipt has status failed AND dispatch_status dispatched: failure wins;
   never claim sent-success or ask if the rejected item is audible.
7. Receipt is only unverified: ask about audibility; do not interrupt possibly
   playing music with an unsolicited alternative.
8. User requested an exact title: explain rejection, no silent replacement.
9. Alternative already attempted: stop retries and report actual outcome.
10. Repair-only request: inspect logs/edit skill, no valid playback commands.
11. Alternative accepted but unverified: report the alternative's receipt and
    ask the short audibility question, not a stale first-candidate failure.
12. Missing current source IDs: no invented request/lifecycle IDs and no
    fabricated confirmation or preference evidence.

## Verification boundaries

Read back SKILL.md and this reference after edits. Check all required branches
are explicitly covered and no existing retry/authorization safeguard was removed.
Report this as documentation/static review only. End-to-end behavior and audible
playback require a separate user-authorized real listening attempt.
