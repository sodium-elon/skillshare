# Catalog verification before dispatch (iTunes / Apple Music)

Ground song/album commands against the LIVE iTunes Search API. For playlists,
use the live Apple Music playlist page as described below. Availability belongs
to the subscription storefront, not the musical culture requested. Use the
configured account storefront when known; SE is the resolver default, not proof
of the subscription country.

A fully inspected live Apple Music album page is also sufficient song/album
catalog evidence when it establishes the exact title, artist, catalog identity,
storefront and relevant tracklist. Check era/language constraints independently;
a modern compilation release date alone does not date its recordings. A second
iTunes lookup is not mandatory after that evidence is sufficient. Unsupported
extraction should lead to browser inspection, not repeated failed extracts.
This is not permission to bypass an approval-blocked lookup via a new tool,
inline Python, helper, or transport. Use sufficient already obtained evidence,
or await the original approval when the missing fact is essential.

## Workflow

1. Artist lookup, to disambiguate same-named acts:
   `GET https://itunes.apple.com/search?term=<artist>&entity=musicArtist&country=X`
   Filter by `primaryGenreName` (e.g. the Quebec band Harmonium shows up as
   "Musique francophone", NOT "Easy Listening"/"Electronic"/"Pop").

2. Album lookup, find the release in the target era:
   `GET .../search?term=<artist> <year>&entity=album&country=X`
   Match on `releaseDate` year + genre.

3. VERIFY THE TRACK EXISTS — do not trust the most-famous-title assumption:
   `GET https://itunes.apple.com/lookup?id=<collectionId>&entity=song&country=X`
   prints the full album tracklist. Confirm your chosen track is actually on
   the catalog version of the album before dispatching.

## Pitfalls discovered

- **"First single" / earliest release may not be in the catalog.** Pre-fame,
  non-album, or vinyl-only singles often never made it to digital distribution.
  When a user asks for an artist's "first single" or "debut release", research
  the full discography first (Wikipedia, AllMusic), then verify each candidate
  against the catalog starting from the earliest. If the true first release is
  absent, play the earliest catalog-available release and briefly note the gap
  (e.g. "His actual first single was X from 2005, but that never hit digital —
  the earliest you can stream is Y"). Do not silently substitute without
  explaining.

- **"International Version" tracklists differ from the original release.**
  Harmonium's 1974 debut is in the catalog as "Harmonium (International
  Version)" and DOES NOT contain the oft-cited "Un bonhomme" — but it DOES
  contain "Pour un instant" (which readers/fans flag as the timeless 70s Quebec
  gem). Never assume a song is on an album from its reputation; read the
  tracklist. If the famous track is absent, pick the catalog-present track that
  still fits taste and state the reason.

- **Track-level search terms can miss the intended hit.** Querying
  "un bonhomme harmonium" as entity=song returned unrelated classical cover
  results. Go through artist -> album -> lookup tracklist instead of trying to
  match the exact song title in a term search.

- Same-named bands overload term searches; always resolve the artist identity
  first and narrow by genre + era.

## Dispatch

Call `music_playback_dispatch` with the verified Apple Music command.
It invokes the sole `ha_conversation.py --script play_alexa_media` transport internally.
Do not invoke the helper directly from an agent tool or substitute another transport.
The default approved target is Echo 5th Right; unknown targets fail closed.
Success = JSON result with `"ok": true`. That means **sent**, not **playing** —
only John's audible report confirms, per the main SKILL.md contract. After a
successful dispatch, record a lifecycle event with
`hermes-music-memory lifecycle --status dispatched` and append the artist to
references/artist-vocabulary.txt if new.


## Named playlists for Alexa

Search → open → confirm → select → dispatch. Before the playback tool call,
record CURRENT-request evidence from the opened Apple Music page: exact live
title, curator, stable playlist ID and final URL, page storefront (account
storefront only if actually known), and visible track/artist pairs with whether
the list is partial or complete. Explain why the selection fits the requested
language/era/mood. Generate the spoken command from that confirmed identity.
Do not reuse a failed candidate for a new broad recommendation: research and
confirm a different suitable playlist. An explicit exact-title test is distinct.
Do not dispatch based on history, a search snippet, invented names, or a page
you could not inspect. If verification fails, continue research or report that
failure; never silently start default music, a station, or another media kind.

Before dispatch, inspect a real live Apple Music playlist page, not just a search
snippet. Retain the title, curator, stable playlist ID/URL, storefront, and the
visible title/artist track pairs in the session. Clearly distinguish a partial
tracklist from the complete one. Prefer a suitable Apple editorial playlist with
an unambiguous spoken name when alternatives satisfy the same request; a public
third-party playlist can exist on the web without being resolvable by Alexa name.
Do not assert Alexa compatibility before a successful observed playback result.
If availability or identity is weak, investigate another candidate before sending
any command. Never use the song-only iTunes search as proof a playlist is missing.

After dispatch compare the actual reported track with the inspected tracks.
Membership supports the result without uniquely identifying the playlist. Missing
from a partial listing proves nothing; missing from a complete listing indicates
wrong music. Existing music advancing is not proof the new playlist started.
On explicit rejection or the user's failure report, a delegated DJ selection may
try one newly verified alternative preserving all constraints. No automatic retry
on uncertainty alone and no endless fallback loop.
