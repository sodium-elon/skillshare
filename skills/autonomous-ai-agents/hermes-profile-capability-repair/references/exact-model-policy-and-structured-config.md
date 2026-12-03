# Exact model policy and native-YAML configuration

## Scope and authority

Use for explicit multi-profile primary/fallback changes. Load the bundled Hermes skill for current commands, consult official configuration docs, and inspect the installed CLI for structured-value handling. Do not modify bundled skills to record local procedures.

John requested default, sportscoach, coder and music/DJ share GPT-6.1-sol (openai-codex) with only DeepSeek V4 Pro (openrouter). The catalog returned `deepseek/deepseek-v4-pro` and a dated variant. Use the verified exact ID, not a guessed bare model name. Recheck catalog when applying later requests.

## Structured-value trap

The inspected `set_config_value` coerced booleans/numbers but not JSON lists. A successful `hermes config set fallback_providers '[...]'` therefore produced a YAML string. Parsing the file and asserting `isinstance(value, list)` exposed the error. Numeric dotted navigation preserved existing list nodes but did not grow lists.

## Supported repair pattern

Use `hermes config edit` with a temporary executable editor rather than direct config-file writes. The editor must receive the filename supplied by Hermes, back it up, parse YAML, modify only requested keys, and preserve unrelated configuration. Use the installed Hermes Python interpreter with PyYAML available.

Illustrative editor body (substitute catalog-verified choices):

```python
import sys, shutil, datetime
from pathlib import Path
import yaml
p = Path(sys.argv[1])
c = yaml.safe_load(p.read_text())
assert isinstance(c, dict)
stamp = datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S')
shutil.copy2(p, p.with_name(p.name + '.model-policy-backup-' + stamp))
c.setdefault('model', {}).update(default='gpt-6.1-sol', provider='openai-codex')
# When switching to a built-in provider, remove only stale custom endpoint fields.
for key in ('base_url', 'api_key', 'api', 'api_mode'):
    c['model'].pop(key, None)
c['fallback_providers'] = [
    {'provider': 'openrouter', 'model': 'deepseek/deepseek-v4-pro'}
]
for key in ('fallback_model', 'fallback_provider'):
    c.pop(key, None)
# Only when inheritance was requested:
for key in ('model', 'provider', 'base_url', 'api_key', 'api_mode'):
    if key in c.get('delegation', {}):
        c['delegation'][key] = ''
p.write_text(yaml.safe_dump(c, sort_keys=False, allow_unicode=True))
```

Set `EDITOR` to the executable and invoke `hermes config edit`, then `hermes --profile NAME config edit` for each authorized profile. `EDITOR` is one executable pathname, not a shell command line: an interpreter/script/arguments string can be treated as one nonexistent executable. Put interpreter arguments in an executable wrapper with a shebang, quote the supplied filename, and use a pinned interpreter. Test the actual supported config-edit path in an isolated HOME/HERMES_HOME fixture; directly testing the callback alone misses this integration boundary. Do not write credential values into logs. Backups may contain secrets: preserve restrictive permissions, do not attach or publish them.

## Verification

- Parse each profile config, assert the exact primary/provider and one-element fallback list.
- Check legacy fallback keys, delegation pins, model routes and model-selecting environment overrides.
- Distinguish specialty auxiliary tasks from the main conversation chain; report untouched auxiliary settings.
- Verify usable profile-scoped auth separately from model catalog presence.
- Report saved configuration separately from running/cached agent behavior.
- Restart only explicitly authorized services; preserve unaffected gateways and verify new PIDs/health after reload.
- Do not reset conversations or mutate stored histories merely to erase an old model selection without explicit scope.

The session verified saved configs and absence of the inspected process environment overrides. It did not verify restarted profiles or a live fallback invocation. Never upgrade those checks into runtime proof.
