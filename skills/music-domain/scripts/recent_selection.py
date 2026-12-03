"""Read recent dispatch evidence; never play music or write preferences."""

import argparse
import json
from datetime import UTC, datetime


def feedback_target(rows, now, max_age_minutes=30):
    if not rows:
        return None
    latest = rows[0]
    age = (now - latest["observed_at"]).total_seconds()
    if not 0 <= age <= max_age_minutes * 60:
        return None
    # Do not fall back to an older success after a newer failed/pending request.
    if latest["status"] not in ("dispatched", "confirmed"):
        return None
    # Artist radio/playlists cannot identify the song actually heard.
    if latest["entity_type"] != "song":
        return None
    return latest


def recent(store, person):
    with store._connect() as conn:
        cursor = conn.execute(
            """
            SELECT i.id AS request_id, i.ingestion_key, e.entity_type,
                   e.name, e.artist_name, i.context, i.source_platform,
                   i.source_session_id, i.observed_at,
                   COALESCE(l.status, 'requested') AS status
            FROM music.effective_preference_interactions i
            JOIN music.preference_entities e ON e.id = i.entity_id
            LEFT JOIN LATERAL (
                SELECT status FROM music.playback_lifecycle
                WHERE request_interaction_id = i.id
                ORDER BY observed_at DESC, id DESC LIMIT 1
            ) l ON TRUE
            WHERE i.person_key = %s AND i.interaction_kind = 'request'
              AND i.observed_at >= now() - interval '24 hours'
            ORDER BY i.observed_at DESC, i.id DESC LIMIT 10
        """,
            (person,),
        )
        names = [column.name for column in cursor.description]
        return [dict(zip(names, row, strict=True)) for row in cursor.fetchall()]


def main():
    from music_preferences.memory import MusicPreferenceStore

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--person", default="john")
    args = parser.parse_args()
    rows = recent(MusicPreferenceStore.from_env(), args.person)
    target = feedback_target(rows, datetime.now(UTC))
    print(
        json.dumps(
            {"recent_requests": rows, "feedback_target": target, "needs_clarification": target is None}, default=str
        )
    )


if __name__ == "__main__":
    main()
