import os
from pathlib import Path

from aether.core.hypergraph import load_graph, save_graph

ROOT = Path(__file__).resolve().parents[2]
MAX_DEPTH = 32
SKIP_DIRS = {"node_modules", ".git", "dist", "dist-tests", "__pycache__"}


def _source_files(source_root):
    files = []
    for current, directories, names in os.walk(source_root, followlinks=False):
        current_path = Path(current)
        depth = len(current_path.relative_to(source_root).parts)
        directories[:] = sorted(
            name for name in directories
            if name not in SKIP_DIRS
            and not (current_path / name).is_symlink()
            and depth < MAX_DEPTH
        )
        for name in sorted(names):
            path = current_path / name
            if path.suffix == ".ts" and path.is_file() and not path.is_symlink():
                files.append(path)
    return sorted(files)


def inspect_repository(root=None):
    source_root = Path(root).resolve() if root else ROOT / "src"
    graph = load_graph()
    known = {node["id"] for node in graph["nodes"]}
    files = _source_files(source_root) if source_root.is_dir() else []
    base_root = ROOT if source_root.is_relative_to(ROOT) else source_root
    added = 0
    for path in files:
        relative = path.relative_to(base_root).as_posix()
        node_id = "module:" + relative
        if node_id not in known:
            graph["nodes"].append({
                "id": node_id,
                "type": "module",
                "name": path.name,
                "sti": .25,
                "updated_at": None,
            })
            known.add(node_id)
            added += 1
    save_graph(graph)
    return {
        "indexed": added,
        "total": len(files),
        "coverage": added / len(files) if files else 0.0,
    }
