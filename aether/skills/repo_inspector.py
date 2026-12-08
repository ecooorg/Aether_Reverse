"""Repository inspection backed by the deterministic structural indexer."""
from pathlib import Path

from aether.skills.structural_indexer import index_repository

ROOT = Path(__file__).resolve().parents[2]


def inspect_repository(root=None):
    """Refresh the real graph; return coverage and whether the snapshot changed."""
    result = index_repository(source_root=root) if root else index_repository()
    return {
        "indexed": result["nodes"],
        "total": result["modules"] + result["tests"],
        "coverage": result["coverage"],
        "hyperedges": result["hyperedges"],
        "changed": result["changed"],
        "indexer": result["indexer"],
    }
