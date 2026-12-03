#!/usr/bin/env bash
# Switch active gh CLI user or authenticate a new account in ~/.config/gh/hosts.yml
#
# Usage:
#   gh-switch-user.sh johnroma         # authenticate johnroma via token (prompts)
#   gh-switch-user.sh johnroma <token> # authenticate with token directly
#   gh-switch-user.sh                  # list authenticated accounts
#
# gh stores multiple accounts under github.com/users/<username>.
# The active account is set by github.com.user in hosts.yml.
#
# WARNING: In headless environments, gh auth login --web will fail (device code timeout).
# Always use gh auth login --with-token and provide a Personal Access Token.

set -euo pipefail

_HOSTS_FILE="$HOME/.config/gh/hosts.yml"
_HOSTS_DIR=$(dirname "$_HOSTS_FILE")
mkdir -p "$_HOSTS_DIR"

# Ensure hosts.yml exists with basic structure
if [ ! -f "$_HOSTS_FILE" ]; then
  cat > "$_HOSTS_FILE" <<EOF
github.com:
    users:
    git_protocol: https
EOF
fi

# List existing accounts
list_accounts() {
  echo "GitHub CLI accounts in $_HOSTS_FILE:"
  if grep -q "^    users:" "$_HOSTS_FILE"; then
    awk '/^    users:/,/^    [a-z]/ {if ($1 ~ /^[a-z]/ && $1 != "git_protocol") print "  - " $1}' "$_HOSTS_FILE" | sort
  else
    echo "  (none)"
  fi
  echo ""
  echo "Active account:"
  grep "^    user:" "$_HOSTS_FILE" 2>/dev/null | sed 's/user:/  /' || echo "  (not set)"
}

# Get current active user
current_user() {
  grep "^    user:" "$_HOSTS_FILE" 2>/dev/null | awk '{print $2}'
}

# Set active user (assumes token already stored in hosts.yml)
set_active_user() {
  local username="$1"
  # Verify user exists in hosts.yml
  if ! grep -q "^    $username:" "$_HOSTS_FILE"; then
    echo "Error: '$username' not found in $_HOSTS_FILE" >&2
    echo "Run: gh auth login --with-token" to add it first" >&2
    return 1
  fi
  sed -i "s/^    user:.*/    user: $username/" "$_HOSTS_FILE"
  echo "Switched active account to: $username"
  gh auth status
}

# Authenticate new account with token
auth_user() {
  local username="$1"
  local token="${2:-}"

  if [ -z "$token" ]; then
    echo "Enter Personal Access Token for '$username':"
    read -s token
    echo ""
  fi

  if [ -z "$token" ]; then
    echo "Error: No token provided" >&2
    return 1
  fi

  # Use gh CLI to authenticate — this adds the user to hosts.yml
  echo "$token" | gh auth login --hostname github.com --git-protocol https --with-token

  # Verify authentication and get username
  local gh_user
  gh_user=$(gh api user --jq '.login' 2>/dev/null || true)

  if [ "$gh_user" != "$username" ]; then
    echo "Warning: authenticated as '$gh_user' but expected '$username'" >&2
  fi

  echo "Authenticated: $gh_user"
  gh auth status
}

# Main
case "${1:-}" in
  "")
    list_accounts
    ;;
  --list|-l)
    list_accounts
    ;;
  --current)
    current_user
    ;;
  --set|-s)
    if [ -z "${2:-}" ]; then
      echo "Usage: $0 --set <username>" >&2
      exit 2
    fi
    set_active_user "$2"
    ;;
  --auth|-a)
    if [ -z "${2:-}" ]; then
      echo "Usage: $0 --auth <username> [token]" >&2
      exit 2
    fi
    auth_user "$2" "${3:-}"
    ;;
  *)
    # Default: treat as username to authenticate
    auth_user "$1" "${2:-}"
    ;;
esac