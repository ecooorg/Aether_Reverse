"""Repository-wide isolation for tests that touch Aether's persistent state."""
import pytest


@pytest.fixture(autouse=True)
def isolate_aether_persistent_state(tmp_path, monkeypatch):
    from aether.storage import db
    from aether.core import hypergraph, memory, loop

    state_root = tmp_path / "aether-state"
    memory_root = state_root / "memory"
    state_root.mkdir(parents=True, exist_ok=True)
    db_path = memory_root / "memory.db"
    graph_path = memory_root / "knowledge_graph.json"
    workspace_path = state_root / "workspace.json"
    drives_path = state_root / "homeostasis.json"
    monkeypatch.setenv("AETHER_DB_PATH", str(db_path))
    monkeypatch.setenv("AETHER_GRAPH_PATH", str(graph_path))
    monkeypatch.setenv("AETHER_WORKSPACE_PATH", str(workspace_path))
    monkeypatch.setenv("AETHER_DRIVES_PATH", str(drives_path))
    monkeypatch.setattr(db, "DB_PATH", db_path)
    monkeypatch.setattr(hypergraph, "GRAPH", graph_path)
    monkeypatch.setattr(memory, "WORKSPACE", workspace_path)
    monkeypatch.setattr(loop, "DRIVES_PATH", drives_path)
