#!/bin/zsh
# Saves the one-year sign-in from `claude setup-token` in the Mac's Keychain, where ops/mac/run-task.sh reads it.
# The token is read from the clipboard, so it never appears on screen, in a file or in shell history.
printf 'Now copy the token (it starts with sk-ant-oat), come back to this window and press Return: '
read -r
TOKEN=$(pbpaste | tr -d '[:space:]')
if [[ $TOKEN != sk-ant-oat* ]]; then
  echo "The clipboard does not hold the token. Nothing saved: copy the token and run this again."
  exit 1
fi
echo "Checking that it works (about 20 seconds)..."
if ! (cd /tmp && CLAUDE_CODE_OAUTH_TOKEN=$TOKEN "$HOME/.local/bin/claude" -p "Reply with just: ok" >/dev/null 2>&1); then
  echo "Claude refused that token. Nothing saved: copy the whole token and run this again."
  exit 1
fi
security add-generic-password -U -a "$USER" -s fs101-claude-token -w "$TOKEN" || exit 1
pbcopy </dev/null
echo "Saved. The background jobs will use it from their next run. It lasts one year."
