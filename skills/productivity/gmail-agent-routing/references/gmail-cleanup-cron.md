# Gmail Cleanup Cron Pattern

Use this pattern when one centralized Gmail cron must both keep the mailbox organized and reduce recurring newsletters without silently losing important mail.

## Policy order

For each unread message, fetch metadata headers first (`From`, `Subject`, `List-Unsubscribe`, `List-Unsubscribe-Post`, and `List-Id`). Then classify in this order:

1. **GitHub/dev workflow mail**: apply the existing routing label (for example `coder-github`) and follow the explicit handoff policy.
2. **Account/security**: label `Keep/Account & Security`, mark read, archive. Match sign-ins, security alerts, verification, password, access, new device/card, and suspicious activity.
3. **Receipts/billing**: label `Keep/Receipts & Billing`, mark read, archive. Match invoices, receipts, payment, charge, billing, statements, refunds, and renewals.
4. **Service/legal notices**: label `Keep/Service Notices`, mark read, archive. Match terms, privacy, policy, maintenance, outages, incidents, and deprecations.
5. **Ordinary newsletters/promotions/surveys**: unsubscribe only when an RFC `List-Unsubscribe` URL is actually present. On success, mark read and trash the triggering message. If there is no safe automatic mechanism, label `Cleanup/Review`, mark read, and archive.
6. **Unknown mail**: do nothing; leave it unread and in Inbox for human review.

User wording such as “unsubscribe from any newsletters” does not authorize inventing an unsubscribe action for messages that offer no safe mechanism. File those under review and report them.

## Unsubscribe implementation

- Parse only `https://...` URLs inside the `List-Unsubscribe` header.
- If `List-Unsubscribe-Post` advertises `List-Unsubscribe=One-Click`, issue a POST with body `List-Unsubscribe=One-Click` and `Content-Type: application/x-www-form-urlencoded` (RFC 8058).
- Otherwise, use the listed URL as the normal fallback request.
- Treat only 2xx responses as success. A failed request must not be reported as an unsubscribe; file it under `Cleanup/Review` instead.
- Do not derive unsubscribe links from HTML bodies or click arbitrary marketing links.

## Labels and Gmail API details

- `messages.modify` needs label **IDs**, not label display names. Resolve/create labels once at the start of a run.
- Archive by removing both `INBOX` and `UNREAD`; retain the new user label.
- Trash by adding `TRASH` and removing `INBOX` and `UNREAD`.
- Use `format=metadata` plus `metadataHeaders` for classification. Full message bodies are unnecessary and expand the privacy surface.

## Safe rollout and verification

1. Add a `--dry-run` mode that prints classifications and proposed actions without creating labels, modifying Gmail, or calling unsubscribe URLs.
2. Inspect the dry-run output for false positives before the first live run.
3. Execute the existing cron job once manually after deployment.
4. Verify user labels exist, inspect the latest cron output, and search `is:unread` to confirm the expected residual inbox state.
5. Keep `no_agent=True` jobs silent when no action happens; stdout should be a compact action report only.

## Common detection gap

Not every promotion carries `List-Unsubscribe`, `List-Id`, or a literal “newsletter” subject. Include conservative campaign indicators such as “Introducing”, “survey”, and relevant localized equivalents. When uncertain, use `Cleanup/Review`; do not treat a weak text match as permission to unsubscribe.
