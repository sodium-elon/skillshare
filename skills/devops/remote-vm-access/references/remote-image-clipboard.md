# Remote image clipboard paths over SSH

## Two distinct cases

A macOS terminal such as Ghostty may materialize clipboard pixels as:

```text
/Users/<user>/Library/Caches/clipaste/shot-<id>.png
```

The missing remote path alone does not distinguish these cases:

1. **Ordinary SSH:** only pathname text crossed the connection; image bytes are unavailable.
2. **Custom clipboard bridge:** the pathname is still Mac-local, but image bytes are independently exposed through an SSH reverse-forward and remote clipboard shims.

When the user says this worked previously, investigate case 2 before prescribing a replacement workflow.

## Discovery sequence on the SSH destination

```bash
# 1. Confirm the pasted pathname is not a remote file.
P='/Users/<user>/Library/Caches/clipaste/shot-<id>.png'
[ -e "$P" ] && stat "$P" || printf 'NOT PRESENT: %s\n' "$P"

# 2. Identify session plumbing and reverse forwards.
printf 'SSH_CONNECTION=%s\nSSH_TTY=%s\nTERM=%s\n' \
  "${SSH_CONNECTION-}" "${SSH_TTY-}" "${TERM-}"
ps -o pid,ppid,args -p $$ -p "$PPID"
ss -ltnp

# 3. Look for user-side clipboard adapters.
command -v xclip wl-paste clipboard-path clipaste-paste-stable 2>/dev/null
```

Also search user config/scripts/logs for `clipaste`, `clipboard`, `xclip`, `wl-paste`, or the suspected forwarded port. Inspect prior Hermes sessions when the user explicitly says the setup worked before.

## Known bridge pattern

One working arrangement uses:

- Mac clipaste HTTP service;
- SSH reverse-forward to a loopback port on the remote VM;
- `~/.local/bin/xclip` and `wl-paste` shims that translate ordinary clipboard reads into HTTP requests to that forwarded service;
- optional stable-path helpers such as `clipboard-path` or `clipaste-paste-stable`;
- Hermes `/paste` or `hermes_cli.clipboard.save_clipboard_image()` consuming the shim normally.

Probe the configured endpoint rather than hardcoding assumptions:

```bash
curl -sS --max-time 5 http://127.0.0.1:<forwarded-port>/clipboard/type
curl -sS --max-time 10 \
  -o /tmp/forwarded-clipboard.png \
  http://127.0.0.1:<forwarded-port>/clipboard/image
file /tmp/forwarded-clipboard.png
```

Then test the same abstraction Hermes uses:

```bash
python3 - <<'PY'
from pathlib import Path
from hermes_cli.clipboard import has_clipboard_image, save_clipboard_image
p = Path('/tmp/hermes-forwarded-clipboard-proof.png')
p.unlink(missing_ok=True)
print('has_image=', has_clipboard_image())
print('saved=', save_clipboard_image(p))
print('size=', p.stat().st_size if p.exists() else 0)
print('signature=', p.read_bytes()[:8].hex() if p.exists() else '')
PY
```

A valid PNG starts with `89504e470d0a1a0a`. If the bridge succeeds, load/analyze the fetched image immediately. Do not keep insisting the image is inaccessible merely because the Mac pathname is absent.

## Application-layer pitfall

A terminal may send the Mac temp path as a **non-empty bracketed-paste payload**. An application that only checks the forwarded clipboard for an empty/image-only paste can therefore miss a perfectly healthy bridge and insert `/Users/...` as text.

Correct handling:

1. Recognize clipaste temp-path and `file://` forms as an image-paste intent.
2. Read the forwarded clipboard through the normal clipboard abstraction.
3. Attach the fetched image.
4. Suppress the useless Mac-local pathname only after attachment succeeds.
5. Preserve ordinary text and unrelated local paths.
6. Regression-test path recognition plus existing empty/text paste behavior.

## Fallback only after bridge failure

If no bridge exists or the end-to-end probe fails:

1. upload with `scp`/`sftp` and paste the remote path;
2. use a Mac-side `pngpaste | ssh ...` helper;
3. use Telegram/Discord/Slack image upload;
4. use a reachable URL when privacy permits.

Label commands by execution side. For John, troubleshoot one command at a time when his input is required.

## Response discipline

Do not say “SSH cannot forward the screenshot” until custom plumbing has been checked. Prefer:

> The pathname itself is Mac-local. I’m checking whether your existing reverse-forwarded clipboard bridge still exposes the pixels independently.
