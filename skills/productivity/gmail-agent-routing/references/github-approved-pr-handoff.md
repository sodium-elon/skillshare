# GitHub Approved PR Handoff Case Study

## Symptom

A Gmail cron saw a GitHub approval email and posted a notification using the Coder Telegram bot token. John expected Elon/Coder to follow the approved-PR deployment workflow, but nothing happened.

## Root cause

A bot outbound message is not an inbound agent turn. Sending through the Coder bot token only posts text to the chat. Telegram bots do not consume their own outbound messages, so the Coder profile never received a user message and never loaded the approved-PR skill.

## Durable fix pattern

Patch the centralized Gmail cron route so GitHub messages do three separate things:

1. Add a traceable Gmail label such as `coder-github`.
2. Notify the human via the Coder bot for visibility.
3. Launch an explicit detached Coder run:

```bash
hermes --profile coder --yolo \
  --skills approved-pr-production-deploy,github-email-pr-response \
  chat -q "$(cat "$PROMPT_PATH")"
```

The launch prompt should include the Gmail id, sender, subject, snippet/body excerpt, classification, and the instruction to use live GitHub/MCP as source of truth.

## Implementation details worth preserving

- Store launched Gmail message ids in JSON state so the recurring cron does not launch duplicate deployments.
- Write a timestamped log per launched agent run.
- Use a runner shell script that appends both stdout and stderr to the log.
- Send a completion notification with exit code and log tail.
- Write the long prompt to a `.prompt.txt` file and pass `chat -q "$(cat \"$PROMPT_PATH\")"` to avoid quoting issues.
- Use `start_new_session=True` in Python `subprocess.Popen` so the target agent survives the cron process.

## Minimal Python launch skeleton

```python
prompt_path.write_text(prompt)
runner = r'''
set +e
{
  echo "# runner started $(date -Is)"
  hermes --profile coder --yolo --skills approved-pr-production-deploy,github-email-pr-response chat -q "$(cat "$PROMPT_PATH")"
  rc=$?
  echo "# runner finished $(date -Is) rc=$rc"
} >> "$LOG_PATH" 2>&1
# send completion notification here
exit "$rc"
'''
subprocess.Popen(
    ['/bin/bash', '-lc', runner],
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL,
    stdin=subprocess.DEVNULL,
    cwd='/home/john',
    env=env,
    start_new_session=True,
)
```

## Verification checklist

- `python3 -m py_compile <cron_script>` passes.
- Target profile lists the expected skills as enabled.
- Classifier returns the expected action, e.g. `approved_pr`.
- For a missed email, manually invoke the launch function once and confirm a running Hermes process/log appears.
- Read the log tail until the target agent either completes or reports a blocker.

## What not to encode

Do not save the specific PR number, commit SHA, project path, or transient provider/model errors as durable skill instructions. Those are session artifacts. The reusable lesson is the explicit agent-launch handoff pattern.
