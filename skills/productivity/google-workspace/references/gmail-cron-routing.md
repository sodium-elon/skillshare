# Gmail Cron Routing Patterns

Use this when a single Gmail-processing cron job must hand off subsets of mail to another Hermes profile/agent without creating a second polling cron.

## Pattern: one cron, multiple handlers

- Keep the Gmail polling/unsubscribe job centralized in one profile when the user asks to avoid parallel cron jobs.
- Classify messages inside that one script by sender/domain/headers.
- For routed messages, apply a Gmail label and optionally send a platform notification to the target profile/user chat with enough identifiers for follow-up.
- Do not auto-unsubscribe account/security/billing/CI notifications. Treat domains such as Google, GitHub, Apple, Microsoft, Stripe, banks, and cloud providers as protected unless the user explicitly says otherwise.

## Gmail API pitfalls

### Labels

`gmail modify --add-labels` expects Gmail label IDs, not display names.

```bash
$GAPI gmail labels
$GAPI gmail modify MESSAGE_ID --add-labels Label_2
```

If a script has a human label such as `coder-github`, resolve it first:

```python
def get_label_id(label_name):
    labels = run_gmail_command(['gmail', 'labels'])
    for label in labels:
        if label.get('name') == label_name:
            return label.get('id')
    raise RuntimeError(f'Gmail label not found: {label_name}')
```

Create labels with the Gmail API directly if the wrapper only lists labels.

### Full message format

Raw `users.messages.get(..., format='full')` results usually do **not** expose top-level `from` or `subject`; those are headers under `payload.headers`. Normalize headers into a dict and read them case-insensitively.

```python
def header_value(message, name, default=''):
    headers = message.get('headers', {}) or {}
    wanted = name.lower()
    for key, value in headers.items():
        if key.lower() == wanted:
            return value or default
    return default
```

Avoid naming local loop variables `header_value` if a helper has the same name; Python will treat it as a local and break calls made earlier in the function.

## Handoff choices

- **Label-only handoff:** label message (e.g. `coder-github`), mark read, leave in inbox. Target agent/user can inspect later.
- **Telegram ping handoff:** send a `hermes send` or bot API message containing sender, subject, label, message ID, and snippet.
- **True autonomous agent handoff:** call `hermes --profile <profile> -z '<self-contained prompt>'` from the same script. Only do this deliberately; it spends model tokens and may run tools. Passing a Telegram bot's own outbound message does not make that bot/agent process the message because Telegram bots do not receive their own sent messages as updates.

## Verification

Test with a real message ID:

1. Mark it unread.
2. Run the cron script manually.
3. Fetch the message metadata directly and confirm expected label IDs and `UNREAD` removal.
4. Confirm the intended notification or agent invocation happened.

Keep the script quiet when no actions occur if the cron uses `no_agent=True`; non-empty stdout is delivered to the user.