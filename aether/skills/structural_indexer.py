"""Deterministic structural index of TypeScript source and tests."""
import hashlib
import os
import re
from pathlib import Path

from aether.core.hypergraph import load_graph, save_graph

INDEXER_VERSION = "indexer@1"
SKIP_DIRS = {".git", "node_modules", "dist", "dist-tests", "__pycache__"}
MAX_DEPTH = 32
IMPORT_RE = re.compile(r"""\b(?:import|export)\s+(?:type\s+)?(?:[^'";]*?\s+from\s*)?['"]([^'"]+)['"]""")
DYNAMIC_IMPORT_RE = re.compile(r"""\bimport\(\s*['"]([^'"]+)['"]\s*\)""")
EXPORT_RE = re.compile(r"""\bexport\s+(?:default\s+)?(?:async\s+)?(?:function|class|const|let|var|interface|type|enum)\s+([A-Za-z_$][\w$]*)""")
EXPORT_LIST_RE = re.compile(r"""\bexport\s*\{([^}]+)\}""")
MCP_NAME_RE = re.compile(r"""\bname\s*:\s*['"]([a-zA-Z0-9_.-]+)['"]""")
CLI_CASE_RE = re.compile(r"""\bcase\s+['"]([a-z][a-z0-9-]*)['"]\s*:""")


def _walk_ts(root):
    root = Path(root)
    found = []
    if not root.is_dir():
        return found
    for current, directories, names in os.walk(root, followlinks=False):
        current_path = Path(current)
        depth = len(current_path.relative_to(root).parts)
        directories[:] = sorted(
            name for name in directories if name not in SKIP_DIRS
            and not (current_path / name).is_symlink() and depth < MAX_DEPTH
        )
        for name in sorted(names):
            path = current_path / name
            if path.suffix == ".ts" and path.is_file() and not path.is_symlink():
                found.append(path)
    return sorted(found, key=lambda item: item.relative_to(root).as_posix())


def _resolve_import(source, specifier, source_root, module_paths):
    if not specifier.startswith("."):
        return None
    base = (source.parent / specifier).resolve()
    candidates = [base]
    if base.suffix in {".js", ".mjs"}:
        candidates.insert(0, base.with_suffix(".ts"))
    elif not base.suffix:
        candidates.extend((base.with_suffix(".ts"), base / "index.ts"))
    for candidate in candidates:
        try:
            if candidate.is_relative_to(source_root):
                relative = candidate.relative_to(source_root).as_posix()
                if relative in module_paths:
                    return relative
        except (OSError, ValueError):
            continue
    return None


def _exports(text):
    names = set(EXPORT_RE.findall(text))
    for group in EXPORT_LIST_RE.findall(text):
        for item in group.split(","):
            name = item.strip().split(" as ")[0].strip()
            if re.fullmatch(r"[A-Za-z_$][\w$]*", name):
                names.add(name)
    return sorted(names)


def _edge(source, relation, target):
    return {
        "sources": [source], "relation": relation, "targets": [target],
        "strength": 1.0, "confidence": 0.8, "evidence_count": 0,
        "evidence_ids": [], "origin": "structural", "status": "active",
    }


def index_repository(root=None, source_root=None, graph=None):
    """Build a deterministic graph snapshot without model calls or command execution."""
    repository_root = Path(root).resolve() if root else Path(__file__).resolve().parents[2]
    sources = Path(source_root).resolve() if source_root else repository_root / "src"
    if not sources.is_relative_to(repository_root):
        raise ValueError("source_root must be inside the repository root")
    module_files = _walk_ts(sources)
    module_paths = {path.relative_to(sources).as_posix() for path in module_files}
    tests_root = repository_root / "tests"
    test_files = [p for p in _walk_ts(tests_root) if p.name.endswith((".test.ts", ".spec.ts"))]
    nodes, edges = {}, {}

    for path in module_files:
        repo_path = path.relative_to(repository_root).as_posix()
        text = path.read_text(encoding="utf-8")
        node_id = "module:" + repo_path
        nodes[node_id] = {
            "id": node_id, "type": "module", "name": path.name, "path": repo_path,
            "content_hash": "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest(),
            "origin": "structural", "status": "active", "evidence_ids": [],
            "sti": 0.0, "indexer": INDEXER_VERSION, "exports": _exports(text),
        }
        imports = set(IMPORT_RE.findall(text) + DYNAMIC_IMPORT_RE.findall(text))
        for specifier in sorted(imports):
            target = _resolve_import(path, specifier, sources, module_paths)
            if target is not None:
                target_id = "module:" + (sources / target).relative_to(repository_root).as_posix()
                edges[(node_id, "imports", target_id)] = _edge(node_id, "imports", target_id)

    for path in test_files:
        repo_path = path.relative_to(repository_root).as_posix()
        node_id = "test:" + repo_path
        text = path.read_text(encoding="utf-8")
        nodes[node_id] = {
            "id": node_id, "type": "test", "name": path.name, "path": repo_path,
            "content_hash": "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest(),
            "origin": "structural", "status": "active", "evidence_ids": [],
            "sti": 0.0, "indexer": INDEXER_VERSION,
        }
        imports = set(IMPORT_RE.findall(text) + DYNAMIC_IMPORT_RE.findall(text))
        for specifier in sorted(imports):
            target = _resolve_import(path, specifier, sources, module_paths)
            if target is not None:
                target_id = "module:" + (sources / target).relative_to(repository_root).as_posix()
                edges[(target_id, "tested_by", node_id)] = _edge(target_id, "tested_by", node_id)

    mcp_file = sources / "mcp-server.ts"
    if mcp_file.is_file() and not mcp_file.is_symlink():
        source_id = "module:" + mcp_file.relative_to(repository_root).as_posix()
        for name in sorted(set(MCP_NAME_RE.findall(mcp_file.read_text(encoding="utf-8")))):
            tool_id = "mcp_tool:" + name
            nodes[tool_id] = {
                "id": tool_id, "type": "mcp_tool", "name": name,
                "path": mcp_file.relative_to(repository_root).as_posix(),
                "origin": "structural", "status": "active", "evidence_ids": [],
                "sti": 0.0, "indexer": INDEXER_VERSION,
            }
            edges[(source_id, "exposes", tool_id)] = _edge(source_id, "exposes", tool_id)

    for path in module_files:
        if "cli" not in path.name.casefold():
            continue
        source_id = "module:" + path.relative_to(repository_root).as_posix()
        for name in sorted(set(CLI_CASE_RE.findall(path.read_text(encoding="utf-8")))):
            command_id = "cli_command:" + name
            nodes[command_id] = {
                "id": command_id, "type": "cli_command", "name": name,
                "path": path.relative_to(repository_root).as_posix(),
                "origin": "structural", "status": "active", "evidence_ids": [],
                "sti": 0.0, "indexer": INDEXER_VERSION,
            }
            edges[(source_id, "exposes", command_id)] = _edge(source_id, "exposes", command_id)

    current = graph if graph is not None else load_graph()
    kept_nodes = [
        item for item in current.get("nodes", [])
        if not (item.get("origin") == "structural"
                and str(item.get("path", "")).startswith(("src/", "tests/")))
    ]
    kept_edges = [item for item in current.get("hyperedges", []) if item.get("origin") != "structural"]
    merged_nodes = {item["id"]: item for item in kept_nodes}
    merged_nodes.update(nodes)
    merged_edges = {
        (tuple(item["sources"]), item["relation"], tuple(item["targets"])): item
        for item in kept_edges
    }
    merged_edges.update(edges)
    result = {
        "schema_version": 2,
        "nodes": sorted(merged_nodes.values(), key=lambda item: item["id"]),
        "hyperedges": sorted(
            merged_edges.values(),
            key=lambda item: (tuple(item["sources"]), item["relation"], tuple(item["targets"])),
        ),
    }
    if graph is None:
        save_graph(result)
    return {
        "indexer": INDEXER_VERSION, "modules": len(module_files), "tests": len(test_files),
        "nodes": len(nodes), "hyperedges": len(edges),
        "coverage": 1.0 if module_files else 0.0, "graph": result,
    }
