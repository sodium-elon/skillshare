---
name: gmail-cleanup-cron
description: Use when maintaining a single Gmail polling cron that organizes retained mail, safely unsubscribes ordinary newsletters, keeps the inbox clean, and alerts Telegram only for important new messages.
version: 1.2.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [gmail, cleanup, cron, newsletter, unsubscribe, organization, alerts, telegram]
    related_skills: [google-workspace, himalaya, hermes-agent]
---

# Gmail Cleanup Cron

## Overview

Maintain Gmail hygiene through one recurring script-backed cron job. It should sort mail worth retaining into explicit labels, archive it out of the inbox, unsubscribe only through trustworthy `List-Unsubscribe` headers, leave ambiguous unread mail untouched while filing ambiguous read mail into a reversible review queue, and surface important new mail without turning routine cleanup into notification noise.

When the cron reports success but read messages remain in `INBOX`, follow `references/read-inbox-fallback-and-classification.md`. It covers live-mailbox auditing, safe read/unread fallback behavior, multilingual classifier coverage, TDD seams, and end-to-end cron verification.

When the user wants Telegram pings for important new mail, follow `references/important-mail-alerts.md`. It defines the no-agent stdout delivery contract, importance categories, concise per-message formatting, anti-noise policy, TDD cases, and live cron verification.

This workflow is for the default profile's Google Workspace connection and script at `~/.hermes/scripts/google_workspace_newsletter_unsubscribe.py` unless the user specifies another profile or mailbox.

## When to Use

- The user asks to keep a Gmail inbox organized on an ongoing basis.
- A newsletter/unsubscribe cron needs safer handling, classification, or verification.
- The user wants one centralized Gmail poller rather than parallel cron jobs.
- The user wants important new mail—especially deliveries, orders, security events, or correspondence—surfaced in Telegram while routine cleanup remains quiet.

Do not use this to bulk-delete mail, mass-unsubscribe protected service notices, or change another profile's email automation without explicit direction.

## Safety Model

### Retain and archive

Classify and label messages that are normally worth keeping, then remove `INBOX` and `UNREAD`. Process `in:inbox`, not only unread mail; otherwise historical read mail remains and the inbox never actually becomes clean:

- `Keep/Account & Security` — sign-ins, verification, password, access, security, and account notices.
- `Keep/Receipts & Billing` — invoices, receipts, payments, charges, subscriptions, renewals, and statements.
- `Keep/Service Notices` — terms, privacy, maintenance, incident, outage, suspension-risk, and deprecation notices.
- `Keep/Correspondence` — genuine human support/reply threads that are worth retaining but do not need inbox attention.
- `coder-github` — GitHub mail; file silently and route a summary to Coder's Discord `#coding` channel (see Cross-profile routing below). Do NOT include GitHub in default's cron report.

### Expired one-time verification codes

Detect unambiguous one-time credentials in the subject (for example, `verification code`, `security passcode`, `OTP`, or `authentication code`). If Gmail's `internalDate` is more than one hour old, move the message to `TRASH` and remove `INBOX`/`UNREAD`. Leave fresher codes alone so they remain usable and visible.

**Critical:** The stale-code and stale-alert Gmail searches must exclude already-labeled mail with `-label:coder-github -label:"Keep/Account & Security"`. Without these exclusions, the search finds messages that were already filed and archived in prior runs, re-processes them every tick, and causes infinite re-pinging of routed channels (e.g., Coder Discord).

### Stale security alerts

Search across All Mail—not merely the inbox—for exact `Security alert` messages. Trash these when older than seven days. This preserves current alerts for action while removing stale notices that have no operational value; Gmail Trash provides a reversible 30-day buffer.

### Newsletter handling

1. **Classify newsletters FIRST.** Check `List-Unsubscribe`/`List-Id` headers and newsletter subject patterns before any account/billing/service/correspondence rule. A sender like `support-newsletter@example.com` will match the `support` keyword and be filed as correspondence if newsletter detection runs after it. Only protected domains should override newsletter classification.
2. Identify a newsletter primarily from `List-Unsubscribe` or `List-Id`; supplement with narrow subject patterns for obvious mailings, surveys, or promotions.
3. If `List-Unsubscribe-Post` advertises one-click semantics, send RFC 8058 POST with `List-Unsubscribe=One-Click`. Otherwise use the HTTPS `List-Unsubscribe` URL with GET.
4. On a successful unsubscribe, move the received message to `TRASH` and remove `INBOX`/`UNREAD`.
5. If no safe machine-readable unsubscribe URL exists, add `Cleanup/Review`, archive it, and mark it read. Never claim an unsubscribe occurred.
6. If the unsubscribe request fails, use `Cleanup/Review`, archive it, and report the failure.

### Never automate by guesswork

- Do not auto-unsubscribe Google, banking/payment, source-control, cloud, or account/security mail merely because its headers resemble a list.
- Do not mark genuinely unclassified **unread** mail read or archive it. Unclassified **read** inbox mail should be retained under `Cleanup/Review` and archived out of `INBOX`; otherwise a successful cron can leave the inbox permanently cluttered.
- A `mailto:` unsubscribe requires an email send and therefore needs explicit user approval unless the user has already explicitly authorized that behavior.

## Implementation Steps

1. **Inspect the existing job and script.**
   ```bash
   hermes cron list --all
   python ~/.hermes/skills/productivity/google-workspace/scripts/setup.py --check
   ```
   Completion: the target job, script path, and Google OAuth status are verified.

2. **Inspect labels and the entire live inbox.** Query `in:inbox`, `in:inbox is:read`, and `in:inbox is:unread`; then inspect a metadata sample with sender, subject, label IDs, and classifier route. Cron success and empty stdout are not mailbox evidence.
   ```bash
   python ~/.hermes/skills/productivity/google-workspace/scripts/google_api.py gmail labels
   python ~/.hermes/skills/productivity/google-workspace/scripts/google_api.py gmail search 'in:inbox' --max 50
   ```
   Completion: read/unread counts, label IDs/names, and representative sender/subject patterns are known before editing classification.

3. **Keep automation script-backed.** Use a `no_agent: true` cron job with a script that is silent when no actions occur. Add `--dry-run` to the script so classification can be exercised without Gmail writes.
   Completion: dry-run returns a plain action plan and no Gmail labels/messages are altered.

4. **Use Gmail label IDs for modifications.** Resolve or create user labels through `users.labels.list/create`; `users.messages.modify` expects IDs, not display names.
   Completion: real runs create missing labels once and use their returned IDs.

5. **Execute and verify.** Run the job manually only after the user authorizes the intended ongoing changes:
   ```bash
   hermes cron run JOB_ID
   python ~/.hermes/skills/productivity/google-workspace/scripts/google_api.py gmail search 'is:unread' --max 10
   ```
   Completion: the cron reports its actual actions, labels exist, and remaining unread mail is intentionally unclassified.

## Common Pitfalls

1. **Running verification-code/security-alert checks BEFORE domain classification.** Messages from GitHub, Google, or other protected domains may contain "verify", "security", or similar keywords. If you trash expired codes first, these important service notices get deleted. Always classify by domain (GitHub → coder-github, Google → Keep/Account & Security) before checking for expired verification codes.
2. **Checking newsletter detection AFTER correspondence/service rules.** A newsletter from `support-newsletter@flightaware.com` gets snagged by the `support` keyword in the From header and filed as correspondence — the `is_newsletter()` check never runs. Newsletter detection (List-Unsubscribe/List-Id headers, newsletter subject patterns) must come BEFORE the support/correspondence/account/billing/service checks in the classify chain. Only protected domains should override newsletter classification.
3. **Stale-code/stale-alert searches reprocessing already-labeled mail.** The expired verification code search (`older_than:1h -in:trash`) finds ALL mail matching those keywords — including messages already labeled and archived under `coder-github` or `Keep/Account & Security`. Every cron tick re-processes them, re-counts them, and re-pings Coder Discord in an infinite loop. Always add `-label:coder-github -label:"Keep/Account & Security"` to these searches so already-filed mail is never revisited.
4. **Using sender prefixes as the sole newsletter test.** `noreply@` commonly sends security and billing mail. Classify the subject and protected context first.
5. **Treating HTTP 200 as proof without reporting nuance.** It can represent an unsubscribe confirmation page. Report it as an attempted/successful header-based request, and keep failures in `Cleanup/Review`.
6. **Using label display names in `messages.modify`.** Gmail needs label IDs. Resolve them dynamically.
7. **Leaving read mail behind.** Inbox cleanup must process `in:inbox`, not only `is:unread`; otherwise historical messages accumulate indefinitely. A classifier that returns `unclassified` for every read message is equally broken: safely archive those messages under `Cleanup/Review` while leaving unclassified unread mail visible.
8. **A silent dry run that hides planned filing.** If counters are incremented only after real Gmail writes, `--dry-run` can print nothing while the inbox is full. Dry-run reporting must count planned actions independently of whether `modify()` is suppressed.
9. **Count-only reporting for important mail.** A line such as `Filed: 1 (Keep/Service Notices)` does not tell the user that a package is ready for pickup. Important alerts must include category, sender, and subject; routine cleanup should stay silent.
10. **Alerting on every cleanup action.** With `no_agent: true`, every non-empty stdout becomes a user notification. Do not print newsletters filed, review-queue moves, or generic policy updates unless an important item is also being surfaced.
11. **Forgetting scheduled-job output semantics.** With `no_agent: true`, empty stdout is silent and non-empty stdout is sent verbatim. Keep genuine no-op and routine-only runs empty.
12. **Changing the cron schedule or gateway unnecessarily.** Updating the script takes effect on the next scheduled tick; do not restart profile gateways for this workflow.
13. **Silencing noise instead of routing it.** When a message type produces repetitive reports (e.g., GitHub every 30 min), the fix is to route it to the profile that owns that traffic (Coder Discord), not to silently drop it from the report. Muting without routing hides activity; the user will notice and ask why nothing is being done with it.

## Verification Checklist

- [ ] OAuth authentication is valid.
- [ ] `--dry-run` reports planned classifications without changing Gmail; it is not falsely silent when read inbox mail needs filing.
- [ ] Newsletter detection runs BEFORE correspondence/service/account rules in the classify chain.
- [ ] Stale-code and stale-alert searches exclude already-labeled mail (`-label:coder-github -label:"Keep/Account & Security"`).
- [ ] Retention and review labels exist and are used by label ID.
- [ ] Protected account, security, billing, cloud, and development mail is retained—not unsubscribed.
- [ ] Successful header-based newsletter unsubscriptions are moved to Trash.
- [ ] Missing/failed unsubscribe mechanisms go to `Cleanup/Review`.
- [ ] Unclassified unread mail remains unread in the inbox; unclassified read mail is retained under `Cleanup/Review` and archived.
- [ ] Flight price alerts are parsed from subject and surfaced in the report.
- [ ] Important delivery, order/billing, account/security, and correspondence messages produce concise alerts with category, sender, and subject.
- [ ] Generic service notices, newsletters, and review-queue filing do not create Telegram noise.
- [ ] The cron delivery target is the requested Telegram chat/thread, and the actual cron has been manually exercised after script changes.
- [ ] The cron job remains centralized, enabled, and quiet when no important action requires interruption.
- [ ] GitHub mail is filed silently and routed to Coder's Discord, not included in default's report.
- [ ] After any classification logic change, inspect cron output history (`~/.hermes/cron/output/<job_id>/`) to confirm no repeated reprocessing of the same messages across ticks.

## Report Format

Routine cleanup should produce no output. When important mail occurs, use concise per-message lines with category, sender, and subject, followed only by a compact filing summary if useful:

```
Gmail cleanup:
- Important new mail:
  • [Delivery] Mitt DHL — Ditt paket kan nu hämtas
  • [Billing & Orders] 21RUN — Beställningsbekräftelse TSE0000314926O
- Flight price alerts:
  ✈ Porto: SEK 1,767 (was SEK 1,920)
```

Do not replace important subjects with count-only output. GitHub filing remains excluded from the personal Telegram report because it is routed to Coder. Empty and routine-only runs must produce no stdout.

### Flight price alert parsing

Google Flights price-tracking emails match the pattern `flight to {destination} is now {price} (was {old_price})` in the subject. Parse this with a regex like:

```python
FLIGHT_PRICE_RE = re.compile(
    r"(?:flight to|trip to)\s+(.+?)\s+is now\s+([^(]+?)\s+\(was\s+([^)]+)\)", re.I)
```

Note: prices can contain spaces and commas (e.g., `SEK 1,767`), so use `[^(]` for the new-price group rather than `\S+` or `[\w\s]+`. Surface the parsed destination, new price, and old price at the top of the report — this is actionable travel data, not generic filing noise.

## Cross-profile routing

GitHub notifications are Coder's business, not default's noise. When the script files GitHub mail:

1. File to `coder-github` label silently (no entry in default's report).
2. Send a brief summary to Coder's Discord `#coding` channel via `hermes send --to discord:#coding --profile coder`.
3. Format: count + up to 5 subjects, one per line.
4. Delivery failures must not break Gmail cleanup — wrap in try/except.

Do not silence GitHub mail by omitting it from the report without routing it somewhere actionable. That hides activity instead of fixing the noise problem. The user's correction was: "Why not address the noise instead not to fire it from Coder?" — route to the right channel, don't just mute.

## Recovery

If a classification bug incorrectly trashes important mail (e.g., GitHub messages), use the recovery script:

```bash
python ~/.hermes/skills/productivity/gmail-cleanup-cron/references/recover-trashed-domain-messages.py
```

Edit the script's `DOMAIN_QUERY` and `TARGET_LABEL_NAME` for the affected domain.
