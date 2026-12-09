"""Repository-wide isolation for tests that touch Aether's persistent state."""
import pytest


@pytest.fixture(autouse=True)
def isolate_aether_persistent_state(tmp_path, monkeypatch):
    from aether.storage import db
    from aether.core import hypergraph, memory

    state_root = tmp_path / "aether-state"
    memory_root = state_root / "memory"
    state_root.mkdir(parents=True, exist_ok=True)
    monkeypatch.setattr(db, "DB_PATH", memory_root / "memory.db")
    monkeypatch.setattr(hypergraph, "GRAPH", memory_root / "knowledge_graph.json")
    monkeypatch.setattr(memory, "WORKSPACE", state_root / "workspace.json")
