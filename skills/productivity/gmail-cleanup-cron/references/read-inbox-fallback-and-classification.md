# Read-inbox fallback and classification coverage

Use this reference when the cron is healthy but read messages continue accumulating in Gmail.

## Failure pattern

A successful scheduler run proves only that the script exited zero. It does not prove inbox maintenance occurred. A metadata classifier can repeatedly return `unclassified` while the cron remains silent, leaving every read message in `INBOX` indefinitely.

Audit the live mailbox with all three queries:

- `in:inbox`
- `in:inbox is:read`
- `in:inbox is:unread`

Compare the counts before and after a real run. Inspect representative sender, subject, label IDs, and classifier route—not merely cron status.

## Safe fallback policy

1. Known account, billing, service, correspondence, and development mail: apply the appropriate retention label, remove `INBOX`, and remove `UNREAD` where the policy calls for filing.
2. Known newsletters: follow the existing protected-domain and machine-readable unsubscribe rules.
3. **Unclassified read inbox mail:** apply `Cleanup/Review`, remove `INBOX`, and leave it retained in Gmail.
4. **Unclassified unread mail:** leave it in the inbox and unread for human attention.

This asymmetry keeps the inbox clean without silently hiding mail the user has not seen.

## Classification coverage

Do not assume English-only subjects. Add narrow, tested terms for the mailbox's real traffic, including:

- account recovery: `reset password`, `resetpassword`, `logging into`;
- paid plans: `expiring`, `coding plan`;
- Swedish orders/delivery: `beställningsbekräftelse`, `leverans`, `paket`, `hämtas`, `skickats`, `medlemskap`;
- human support: `customer care`, complaint subjects, localized reply prefixes such as `回复:`;
- marketing review requests: `how would you rate your purchase`.

Prefer sender/subject pairs and protected-domain checks over broad single keywords.

## Testable design

Keep routing pure and deterministic:

```python
def route_message(headers: dict[str, str], label_ids: list[str]) -> tuple[str | None, str]:
    route, reason = classify(headers)
    if route is None and "INBOX" in label_ids and "UNREAD" not in label_ids:
        return "review", "read inbox message requiring filing review"
    return route, reason
```

Write tests before changing production logic for:

- read unknown → review;
- unread unknown → untouched;
- each localized/account/order/support/newsletter rule;
- protected domains remaining protected.

A dry run must report planned filing counts even though Gmail writes are suppressed. An empty dry-run result while `in:inbox` contains read mail is a red flag, not proof that nothing needs doing.

## Verification

After deployment:

1. Run the test suite and syntax check.
2. Execute the organizer once against Gmail.
3. Verify `in:inbox is:read` is zero or consists only of explicitly exempted messages.
4. Verify retention/review labels contain the moved mail.
5. Trigger the actual cron job once and confirm success; do not infer cron integration merely because direct script execution worked.
6. Keep one centralized job and rename its description when its scope expands beyond newsletter unsubscribe.
