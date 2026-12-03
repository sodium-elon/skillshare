# Important-mail alerts from a Gmail cleanup cron

Use this reference when the user wants the existing centralized Gmail poller to interrupt them only for important new mail while routine filing stays silent.

## Delivery contract

For a script-backed `no_agent: true` job:

- non-empty stdout is delivered verbatim;
- empty stdout is silent;
- therefore alert selection and formatting must happen inside the script;
- keep `deliver` pointed at the requested chat/thread (`origin` is correct when the current Telegram conversation is the target).

Do not create a parallel alert cron when the organizer already sees each new inbox message. Extend the centralized job so filing and notification are based on the same one-time classification event.

## Sensible default importance policy

Alert for:

- account and security events;
- billing, orders, payments, renewals, and receipts;
- direct/support correspondence;
- delivery, shipment, tracking, pickup, outage, incident, suspension, or explicit action-required service mail;
- flight-price changes or other user-declared actionable categories.

Do not interrupt for:

- newsletters and promotions;
- generic policy or product-update notices;
- routine filing counts;
- unclassified read mail moved to `Cleanup/Review`;
- repeated messages already processed on a previous tick.

Use narrow sender/subject rules, including localized vocabulary present in the real mailbox. Delivery examples include English `delivery`, `shipment`, `tracking`, `ready for pickup` and Swedish `leverans`, `levereras`, `paket`, `försändelse`, `hämtas`, `skickats`, `på väg`.

## Pure alert seam

Keep importance selection testable independently from Gmail writes:

```python
def important_alert(route: str | None, headers: dict[str, str]) -> str | None:
    ...
```

Return either `None` or a concise line:

```text
[Delivery] Mitt DHL — Ditt paket kan nu hämtas
[Billing & Orders] Shop — Order confirmation 123
[Account & Security] Service — New sign-in detected
[Correspondence] Customer Care — Reply regarding complaint
```

Normalize embedded whitespace in sender and subject before formatting. Parse the display name from the RFC From header; fall back to the address.

## Output policy

Routine cleanup must produce no stdout. When one or more important messages arrive, print one compact Telegram payload containing the important lines and, optionally, a short filing summary. Never bury the sender and subject behind count-only output.

GitHub/CI traffic can remain routed to the coding profile rather than the personal Telegram chat when that is the established ownership boundary.

## TDD and live verification

Write failing tests first for:

1. delivery update → alert;
2. account/security mail → alert;
3. billing/order mail → alert;
4. direct correspondence → alert;
5. generic service notice → no alert;
6. newsletter → no alert.

Then verify the real path:

1. run the full tests and syntax check;
2. run the organizer against the current mailbox;
3. confirm routine/no-op execution has empty stdout;
4. run the actual cron job and confirm success;
5. verify the job still uses the same script, schedule, and Telegram destination;
6. do not inject a fake email merely to manufacture a notification unless the user asks for an end-to-end synthetic delivery test.
