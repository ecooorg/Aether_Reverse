from aether.skills.structural_indexer import INDEXER_VERSION, index_repository


def _write(root, relative, content):
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


def test_indexer_is_deterministic_and_resolves_nested_index_imports(tmp_path):
    _write(tmp_path, "src/main.ts", "import { value } from './nested'; export const main = value;\n")
    _write(tmp_path, "src/nested/index.ts", "export const value = 1;\n")
    _write(tmp_path, "src/alpha/shared.ts", "export const alpha = true;\n")
    _write(tmp_path, "src/beta/shared.ts", "export const beta = true;\n")
    _write(tmp_path, "tests/main.test.ts", "import { main } from '../src/main';\n")
    (tmp_path / "src/nested/cycle").symlink_to(tmp_path / "src", target_is_directory=True)
    first = index_repository(root=tmp_path)
    second = index_repository(root=tmp_path)
    assert first["indexer"] == INDEXER_VERSION
    assert first["modules"] == 4 and first["tests"] == 1
    assert first["graph"] == second["graph"]
    nodes = {item["id"]: item for item in first["graph"]["nodes"]}
    assert "module:src/alpha/shared.ts" in nodes
    assert "module:src/beta/shared.ts" in nodes
    assert nodes["module:src/main.ts"]["content_hash"].startswith("sha256:")
    assert nodes["module:src/main.ts"]["exports"] == ["main"]
    assert nodes["module:src/main.ts"]["last_verified"] is not None
    assert nodes["module:src/main.ts"]["first_seen"] is not None
    assert nodes["module:src/main.ts"]["updated_at"] is not None
    relations = {item["relation"] for item in first["graph"]["hyperedges"]}
    assert {"imports", "tested_by"} <= relations


def test_indexer_ignores_external_imports_and_symlinked_files(tmp_path):
    _write(tmp_path, "src/main.ts", "import fs from 'node:fs'; import x from './linked';\n")
    outside = tmp_path / "outside.ts"
    outside.write_text("export const secret = true;\n", encoding="utf-8")
    (tmp_path / "src/linked.ts").symlink_to(outside)
    result = index_repository(root=tmp_path)
    ids = {item["id"] for item in result["graph"]["nodes"]}
    assert result["modules"] == 1
    assert "module:src/linked.ts" not in ids
    assert not result["graph"]["hyperedges"]


def test_indexer_preserves_non_structural_graph_knowledge(tmp_path):
    _write(tmp_path, "src/main.ts", "export const main = true;\n")
    graph = {"schema_version": 2, "nodes": [
        {"id": "concept:owner", "type": "concept", "name": "owner",
         "origin": "hypothesis", "status": "active", "evidence_ids": []}],
        "hyperedges": []}
    result = index_repository(root=tmp_path, graph=graph)
    ids = {item["id"] for item in result["graph"]["nodes"]}
    assert "concept:owner" in ids and "module:src/main.ts" in ids


def test_indexer_maps_compiled_dist_test_imports_to_src_modules(tmp_path):
    _write(tmp_path, "src/engine.ts", "export const run = () => true;\n")
    _write(tmp_path, "dist/engine.js", "export const run = () => true;\n")
    _write(tmp_path, "tests/engine.test.ts", "import { run } from '../dist/engine.js';\n")
    result = index_repository(root=tmp_path)
    relations = [edge for edge in result["graph"]["hyperedges"] if edge["relation"] == "tested_by"]
    assert len(relations) == 1
    assert relations[0]["sources"] == ["module:src/engine.ts"]
    assert relations[0]["targets"] == ["test:tests/engine.test.ts"]


def test_indexer_counts_real_mcp_tools_not_server_name_and_matches_docs():
    from pathlib import Path
    import re

    root = Path(__file__).resolve().parents[2]
    result = index_repository(root=root, graph={"schema_version": 2, "nodes": [], "hyperedges": []})
    tools = [node for node in result["graph"]["nodes"] if node.get("type") == "mcp_tool"]
    docs = (root / "docs/MCP.md").read_text(encoding="utf-8")
    expected = int(re.search(r"exposes \*\*(\d+) tools\*\*", docs).group(1))
    assert len(tools) == expected
    assert "mcp_tool:reverse" not in {node["id"] for node in tools}
    assert sum(edge["relation"] == "tested_by" for edge in result["graph"]["hyperedges"]) > 0
