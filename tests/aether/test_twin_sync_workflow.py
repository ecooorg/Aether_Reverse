from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_reverse_twin_sync_populates_the_canonical_arena_target() -> None:
    workflow = (ROOT / ".github/workflows/twin-sync.yml").read_text(encoding="utf-8")
    assert 'Path("arena_target") / source' in workflow
    assert 'Path("arena_target/aether")' in workflow
    assert 'Path("arena_target/MANIFEST.json")' in workflow
    assert 'shutil.rmtree(Path("twin")' not in workflow
    assert "compileall -q arena_target" in workflow


def test_reverse_twin_apply_rolls_back_the_actual_arena_target() -> None:
    workflow = (ROOT / ".github/workflows/twin-apply.yml").read_text(encoding="utf-8")
    assert 'rollback_tree(Path("/tmp/twin-baseline"), Path("arena_target"))' in workflow
    assert 'rollback_tree(Path("/tmp/twin-baseline"), Path("twin"))' not in workflow

def test_reverse_arena_patch_checkout_includes_lab_version_source() -> None:
    workflow = (ROOT / ".github/workflows/aether_arena_patch.yml").read_text(encoding="utf-8")
    lab_checkout = workflow.split("repository: ecooorg/Aether_Lab", 1)[1].split("persist-credentials:", 1)[0]
    assert "sparse-checkout:" in lab_checkout
    assert "            polygon\n" in lab_checkout
