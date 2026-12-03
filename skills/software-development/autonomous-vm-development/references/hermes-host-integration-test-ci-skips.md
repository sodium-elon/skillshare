# CI-safe host-integration test skip patterns

Tests that import `hermes_cli` (or `model_tools`, `tools.skills_tool`, etc.) require Hermes Agent installed on the host. In GitHub CI, where Hermes Agent is not installed, these tests crash during collection with `ModuleNotFoundError`.

## Pattern A: try/except with pytest.skip (module-level import)

Use when the Hermes import happens at module level:

```python
import sys
from pathlib import Path

import pytest

sys.path.insert(0, "/home/john/.hermes/hermes-agent")
try:
    from hermes_cli import plugins as host
except ImportError:
    pytest.skip("hermes_cli not available (Hermes Agent not installed)", allow_module_level=True)
```

The `allow_module_level=True` is critical — without it, `pytest.skip()` at module level raises `Skipped` which causes a collection error instead of a clean skip.

## Pattern B: pytest.importorskip (imports inside test functions)

Use when Hermes imports happen inside test functions or when you need to guard multiple imports:

```python
import sys
from pathlib import Path

import pytest

sys.path.insert(0, "/home/john/.hermes/hermes-agent")

# Fails fast at collection time if hermes_cli is missing
pytest.importorskip("hermes_cli", reason="hermes_cli not available (Hermes Agent not installed)")
pytest.importorskip("model_tools", reason="model_tools not available (Hermes Agent not installed)")
```

`pytest.importorskip` searches `sys.path` and skips the entire module if the import fails. This is cleaner than pattern A when you have multiple Hermes imports, but note:
- The `sys.path.insert` must happen BEFORE `importorskip` so it can find the module on the host.
- In CI, where the inserted path doesn't exist, Python falls through to other `sys.path` entries (none of which have `hermes_cli`), so the skip triggers.

## When to use which

- **Pattern A** when the import is at module level and you want the test file to be self-documenting about the skip reason.
- **Pattern B** when you need to guard multiple imports or when the imports are scattered inside test functions.

## Verification

Test locally first (should run all tests):
```
pytest tests/test_plugin.py -q
```

Then simulate CI (no Hermes installed) to confirm clean skip:
```
PYTHONPATH= pytest tests/test_plugin.py -q
# Should show: 1 skipped (or N skipped) — not ERROR during collection
```

## Pitfalls

- `pytest.skip()` without `allow_module_level=True` at module level causes collection errors in pytest, not clean skips.
- `pytest.importorskip` must be called AFTER the `sys.path.insert` that makes the module findable on the host.
- The hardcoded path `/home/john/.hermes/hermes-agent` works on John's VM but will not exist in CI — that's intentional; the skip mechanism relies on the path being absent in CI.