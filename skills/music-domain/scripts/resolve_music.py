"""Invoke the separately owned voice-stack resolver from a text channel.

Usage:
    /home/john/.hermes/hermes-agent/venv/bin/python resolve_music.py "play the song X by Y"

Prints resolver JSON: a {"command": ...} to verify before dispatch, or a
{"clarification": ...}. This adapter does not dispatch playback. Resolver imports
and resolution may use external services; offline tests substitute the module.
"""

import json
import sys

sys.path.insert(0, "/home/john/.hermes/plugins")

from voice_stack.music import resolve  # noqa: E402

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: resolve_music.py '<music request>'", file=sys.stderr)
        raise SystemExit(2)
    print(json.dumps(resolve(None, sys.argv[1]), indent=2, ensure_ascii=False))
