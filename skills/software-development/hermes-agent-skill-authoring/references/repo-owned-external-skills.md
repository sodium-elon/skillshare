# Repo-Owned External Skills

Use this when a project repo owns Hermes skills that a specific profile should load at runtime, but the skills are not part of the Hermes Agent source tree.

## Pattern

1. Put skills in the project repo under a normal skill tree, for example:

```text
<repo>/skills/devops/approved-pr-production-deploy/SKILL.md
<repo>/skills/github/github-email-pr-response/SKILL.md
```

2. Configure the consuming Hermes profile to trust that repo skill root:

```yaml
skills:
  external_dirs:
    - /absolute/path/to/<repo>/skills
```

3. Load skills by categorized path from the launcher or cron job:

```bash
hermes --profile coder --skills devops/approved-pr-production-deploy,github/github-email-pr-response chat -q "..."
```

4. Remove or archive active profile-local duplicates under `$HERMES_HOME/skills/`. Hermes scans local skills before external dirs and refuses ambiguous duplicate names in current builds rather than guessing. Keeping both copies active creates exactly the confusion repo-owned skills are supposed to eliminate.

5. Verify with the actual resolver in the consuming profile before committing or declaring done:

```bash
cd ~/.hermes/hermes-agent
HERMES_HOME=/home/john/.hermes/profiles/coder python3 - <<'PY'
import json
from tools.skills_tool import skill_view
for name in ['devops/approved-pr-production-deploy', 'github/github-email-pr-response']:
    data = json.loads(skill_view(name, preprocess=False))
    print(name, data.get('success'), data.get('skill_dir'))
PY
```

The expected `skill_dir` must point inside the repo-owned `skills/` directory.

## Why this matters

A committed skill is not necessarily the skill a running profile loads. The source of truth is only unambiguous when both conditions are true:

- The repo copy is committed and pushed.
- The runtime profile resolves that skill name/path to the repo copy.

Document this in the project README or operations notes so future agents do not recreate duplicate active copies.
