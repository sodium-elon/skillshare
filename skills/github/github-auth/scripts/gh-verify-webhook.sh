#!/usr/bin/env bash
# Verify webhook exists on a repo and test its connectivity
#
# Usage:
#   gh-verify-webhook.sh owner/repo
#   gh-verify-webhook.sh owner/repo --test   # ping the webhook to verify connectivity
#
# This script checks:
# 1. Active gh CLI account
# 2. Admin permissions on the repo
# 3. Webhook existence
# 4. Optionally pings the webhook

set -euo pipefail

usage() {
  echo "Usage: $0 owner/repo [--test]" >&2
  exit 2
}

if [ $# -lt 1 ] || [[ "$1" == "--help" ]] || [[ "$1" == "-h" ]]; then
  usage
fi

OWNER_REPO="$1"
TEST_WEBHOOK=false

if [ "${2:-}" == "--test" ]; then
  TEST_WEBHOOK=true
fi

# Validate owner/repo format
if ! [[ "$OWNER_REPO" =~ ^[a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+$ ]]; then
  echo "Error: invalid repo format '$OWNER_REPO'. Expected owner/repo." >&2
  exit 1
fi

echo "Checking webhook on: $OWNER_REPO"
echo ""

# 1. Check active gh CLI account
echo "1. Active gh CLI account:"
gh auth status
echo ""

# 2. Check admin permissions on repo
echo "2. Repo permissions:"
PERM_OUTPUT=$(gh repo view "$OWNER_REPO" --json viewerCanAdminister,viewerPermission 2>/dev/null || echo "{}")
echo "$PERM_OUTPUT"
CAN_ADMIN=$(echo "$PERM_OUTPUT" | grep -q '"viewerCanAdminister": true' && echo "true" || echo "false")

if [ "$CAN_ADMIN" != "true" ]; then
  echo ""
  echo "❌ Current account does not have ADMIN permission on $OWNER_REPO"
  echo "   Webhook creation requires ADMIN rights."
  echo "   Switch to an admin account: gh auth switch -u <admin-username>"
  exit 1
fi
echo "   ✓ Has ADMIN permission"
echo ""

# 3. List webhooks
echo "3. Webhooks on $OWNER_REPO:"
HOOKS_OUTPUT=$(gh api "repos/$OWNER_REPO/hooks" 2>/dev/null || echo "[]")
HOOK_COUNT=$(echo "$HOOKS_OUTPUT" | python3 -c "import sys,json; data=json.load(sys.stdin); print(len(data))" 2>/dev/null || echo "0")

if [ "$HOOK_COUNT" -eq 0 ]; then
  echo "   (no webhooks found)"
  exit 0
fi

echo "$HOOKS_OUTPUT" | python3 -c "
import sys, json
hooks = json.load(sys.stdin)
for h in hooks:
    print(f\"  ID: {h['id']}\")
    print(f\"    Name: {h['name']}\")
    print(f\"    Active: {h['active']}\")
    print(f\"    Events: {', '.join(h['events'])}\")
    print(f\"    URL: {h['config']['url']}\")
    print(f\"    Last response: {h['last_response'].get('code', 'N/A')} - {h['last_response'].get('message', 'N/A')}\")
    print()
"
echo "   ✓ Found $HOOK_COUNT webhook(s)"
echo ""

# 4. Test webhook (optional)
if [ "$TEST_WEBHOOK" == "true" ] && [ "$HOOK_COUNT" -gt 0 ]; then
  echo "4. Testing webhooks:"
  FIRST_HOOK_ID=$(echo "$HOOKS_OUTPUT" | python3 -c "import sys,json; data=json.load(sys.stdin); print(data[0]['id'])" 2>/dev/null)
  if [ -n "$FIRST_HOOK_ID" ]; then
    echo "   Pinging webhook $FIRST_HOOK_ID..."
    if gh api "repos/$OWNER_REPO/hooks/$FIRST_HOOK_ID/pings" -X POST &>/dev/null; then
      echo "   ✓ Ping sent successfully"
    else
      echo "   ❌ Ping failed"
    fi
  fi
fi