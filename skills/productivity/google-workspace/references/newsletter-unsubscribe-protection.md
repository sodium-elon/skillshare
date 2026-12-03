# Newsletter Unsubscribe Protection Pattern

When implementing Gmail newsletter auto-unsubscribe (e.g., via cron job script), you must protect critical account/security/billing emails from accidental unsubscription. The script identifies newsletters by patterns in headers and sender addresses, but legitimate service emails often match these patterns too.

## Protection Blacklist Structure

```python
# Protected domains — these should NEVER be auto-unsubscribed from
PROTECTED_DOMAINS = [
    # Core services
    'google.com', 'accounts.google.com', 'gmail.com',
    'apple.com', 'icloud.com',
    'microsoft.com', 'outlook.com', 'live.com',
    
    # Developer platforms
    'github.com', 'gitlab.com', 'bitbucket.org',
    
    # Payment/billing
    'amazon.com', 'aws.amazon.com',
    'stripe.com', 'paypal.com', 'ebay.com',
    
    # Add domain-specific newsletters that are still valuable (e.g., FlightAware)
    'flightaware.com',
]

# Protected sender prefixes — patterns that indicate service/account emails
# These are checked at the START of the email address AND via substring match
PROTECTED_SENDERS = [
    'noreply@',       # No-reply addresses (common for GitHub, Google, etc.)
    'no-reply@',      # Alternative no-reply format
    'notifications@', # System notifications (GitHub PRs, CI, etc.)
    'support@',       # Support teams
    'billing@',       # Billing/invoices
    'accounts@',      # Account management
    'security@',      # Security alerts (2FA, login attempts)
    'admin@',         # Administrative notifications
]
```

## Protection Check Logic

```python
def is_protected_sender(from_addr: str) -> bool:
    """Check if a sender is in the protection blacklist (never unsubscribe)."""
    from_lower = from_addr.lower()

    # Check protected domains (substring match)
    for domain in PROTECTED_DOMAINS:
        if domain in from_lower:
            return True

    # Check protected sender prefixes
    for prefix in PROTECTED_SENDERS:
        # Check prefix at start of email address (before @)
        if from_lower.startswith(prefix):
            return True
        # Also check if prefix appears anywhere (catches noreply-accounts@, support-newsletter@, etc.)
        if prefix.rstrip('@') in from_lower:
            return True

    return False
```

**Key nuance:** The `prefix.rstrip('@') in from_lower` check catches variants like `noreply-accounts@google.com` which don't start with `noreply@` but should still be protected. The `-@` removes the `@` from the pattern for substring matching.

## Handling Protected Senders

When a sender is protected, the script should:

```python
# Protected sender - skip and leave unread for manual review
if is_protected_sender(sender_email) or is_protected_sender(from_field):
    continue  # Skip entirely, leave UNREAD
```

Do NOT mark protected emails as read — the user should manually review these to confirm they're not important.

## Non-Protected "No Unsubscribe Link" Handling

For newsletters that don't have a `List-Unsubscribe` header but are NOT from protected senders:

```python
if not unsubscribe_url:
    # No List-Unsubscribe header, mark for manual review and mark as read
    run_gmail_command(['gmail', 'modify', msg['id'], '--remove-labels', 'UNREAD'])
    no_link.append({
        'id': msg['id'],
        'subject': msg.get('subject', '(no subject)'),
        'from': msg.get('from', '(unknown)'),
        'reason': reason,
        'status': 'no unsubscribe link'
    })
    continue
```

Mark these as read so they don't reappear in every cron run, but report them so the user can review.

## Reporting Structure

Separate the reporting so the user can distinguish:

```python
if studied or unsubscribed or failed or no_link:
    print(f'Newsletter processing completed:')
    if studied:
        print(f'  Studied (whitelisted): {len(studied)}')
    if unsubscribed:
        print(f'  Unsubscribed: {len([u for u in unsubscribed if u["status"] == "unsubscribed"])}')
    if no_link:
        print(f'  No unsubscribe link (marked read): {len(no_link)}')
    if failed:
        print(f'  Failed: {len(failed)}')

    # Show details for each category separately
    if no_link:
        print('\nNo unsubscribe link:')
        for n in no_link[:5]:
            print(f'  {n["from"]} - {n["subject"][:60]}')
```

## Common False Positives

Without protection, these get flagged as newsletters:

- **Google**: `noreply-accounts@google.com` — "You shared some Google Account data with X"
- **GitHub**: `notifications@github.com` — PR run failures, Copilot updates
- **Amazon/AWS**: `no-reply@amazon.com` — Order confirmations, billing
- **Payment**: `billing@stripe.com` — Invoices, receipts
- **Security**: `security@google.com` — 2FA attempts, password changes

These should NEVER be auto-unsubscribed from.

## Testing the Protection

```python
test_cases = [
    'noreply-accounts@google.com',      # Should be protected (domain)
    'notifications@github.com',         # Should be protected (domain)
    'support-newsletter@flightaware.com', # Protected (domain)
    'newsletter@substack.com',          # NOT protected (newsletter)
    'marketing@company.com',            # NOT protected (newsletter)
]

for test in test_cases:
    print(f"{test:50} -> {is_protected_sender(test)}")
```

## Cron Job Pattern

When setting up a newsletter unsubscribe cron job:

```yaml
# hermes cron create
schedule: 'every 30m'
script: google_workspace_newsletter_unsubscribe.py
no-agent: true  # Script stdout delivered directly
```

The script should:
- Exit 0 with no output if no actions were taken (silent success)
- Print a summary only when actions occurred (studied, unsubscribed, failed, no-link)
- Never attempt to unsubscribe from protected senders
- Mark emails as read after processing to avoid reprocessing on next run