from aether.storage import db
from aether.core import hypergraph, memory, loop


def test_persistent_aether_paths_are_redirected_outside_repository(tmp_path):
    assert db.DB_PATH.is_relative_to(tmp_path)
    assert hypergraph.GRAPH.is_relative_to(tmp_path)
    assert memory.WORKSPACE.is_relative_to(tmp_path)
    assert loop.DRIVES_PATH.is_relative_to(tmp_path)
