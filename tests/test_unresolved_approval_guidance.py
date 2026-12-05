"""Guidance-contract tests; not proof of live-agent enforcement."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills/software-development/autonomous-vm-development/SKILL.md'
REFERENCE = SKILL.parent / 'references/scoped-receipt-monitoring-closeout.md'


def test_unresolved_issues_require_a_concrete_decision_request():
    text = SKILL.read_text()
    assert 'Brevity must never hide unresolved issues' in text
    assert 'For every unresolved issue presented, state the concrete remedy and exact approval required' in text
    assert 'When asked for status, list every known unresolved issue regardless of notification cadence' in text
    assert 'Already-approved work must be labeled authorized' in text


def test_reporting_reference_preserves_unresolved_visibility():
    text = REFERENCE.read_text()
    assert '## Unresolved issues and actionable approvals' in text
    assert 'Approval needed: <project>' in text
    assert 'Never mark an incident resolved, drop it from state, reset its clock or suppress a genuine finding merely to shorten a message' in text


def test_new_installed_knowledge_and_source_safeguards_are_both_preserved():
    text = SKILL.read_text()
    assert 'verify symlink modes and guidance bytes' in text
    assert 'pnpm_config_store_dir' in text
    assert 'verifyDepsBeforeRun=error' in text
    harness = (SKILL.parent / 'references/dependency-maintenance-harness-integrity.md').read_text()
    assert 'pnpm_config_ignore_scripts=true' in harness
    assert 'Never rewrite a review artifact to manufacture approval' in harness
