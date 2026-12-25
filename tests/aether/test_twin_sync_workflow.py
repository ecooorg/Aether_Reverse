from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_legacy_arena_target_workflows_are_archived():
    for name in ("twin-sync.yml", "twin-apply.yml", "aether_arena_patch.yml"):
        assert not (ROOT / ".github/workflows" / name).exists(), name

def test_twin_apply_requires_an_explicit_canonical_twin():
    script = (ROOT / "scripts/twin_apply.py").read_text(encoding="utf-8")
    assert 'choices=[Path("twin_genesis"), Path("twin_revers")]' in script
    assert 'default=Path("arena_target")' not in script
