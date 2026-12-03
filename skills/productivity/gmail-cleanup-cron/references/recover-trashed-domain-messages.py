#!/usr/bin/env python3
"""Recover messages from a specific domain that were incorrectly trashed.

Use this when a classification bug caused important mail (e.g., GitHub, Google)
to be moved to TRASH instead of the correct retention label.

Pattern:
1. Search TRASH for messages from the domain (e.g., 'from:github.com in:trash')
2. Get the target label ID (e.g., 'coder-github' → Label_2)
3. Batch-modify: add label ID, remove TRASH/INBOX/UNREAD
4. Report recovery count

Example usage for GitHub recovery:
```bash
python ~/.hermes/skills/productivity/gmail-cleanup-cron/references/recover-trashed-domain-messages.py
```
"""

from pathlib import Path
import json
import sys

TOKEN_PATH = Path.home() / ".hermes" / "profiles" / "default" / "google_token.json"

# Domain and label to recover
DOMAIN_QUERY = "from:github.com OR from:notifications.github.com in:trash"
TARGET_LABEL_NAME = "coder-github"


def main() -> int:
    if not TOKEN_PATH.exists():
        print(f"Error: token not found at {TOKEN_PATH}")
        return 1

    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build

    credentials = Credentials.from_authorized_user_info(json.loads(TOKEN_PATH.read_text()))
    service = build("gmail", "v1", credentials=credentials, cache_discovery=False)

    # Resolve target label ID
    labels = {l["name"]: l["id"] for l in service.users().labels().list(userId="me").execute().get("labels", [])}
    target_label_id = labels.get(TARGET_LABEL_NAME)

    if not target_label_id:
        print(f"Error: label '{TARGET_LABEL_NAME}' not found")
        return 1

    print(f"Target label: {TARGET_LABEL_NAME} ({target_label_id})")

    # Find messages in trash
    trashed = []
    page_token = None
    while True:
        result = service.users().messages().list(
            userId="me", q=DOMAIN_QUERY, pageToken=page_token, maxResults=500
        ).execute()
        trashed.extend(result.get("messages", []))
        page_token = result.get("nextPageToken")
        if not page_token:
            break

    print(f"Found {len(trashed)} messages matching '{DOMAIN_QUERY}'")

    if not trashed:
        print("Nothing to recover")
        return 0

    # Batch recover
    count = 0
    for msg_ref in trashed:
        msg_id = msg_ref["id"]
        service.users().messages().modify(
            userId="me",
            id=msg_id,
            body={
                "addLabelIds": [target_label_id],
                "removeLabelIds": ["TRASH", "INBOX", "UNREAD"],
            },
        ).execute()
        count += 1

    print(f"Recovered {count} messages to '{TARGET_LABEL_NAME}' label")
    return 0


if __name__ == "__main__":
    sys.exit(main())
