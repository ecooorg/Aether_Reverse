import json
from datetime import datetime, timezone

from aether.core.telemetry import collect_storage_snapshot, MAX_GRAPH_BYTES
from aether.storage import db as db_module


def test_storage_snapshot_reports_aggregate_sizes_and_counts_without_content(tmp_path, monkeypatch):
    db_path = tmp_path / "memory.db"
    graph_path = tmp_path / "knowledge_graph.json"
    monkeypatch.setattr(db_module, "DB_PATH", db_path)
    with db_module.connect() as db:
        db.execute("INSERT INTO episodes(content, source) VALUES(?, ?)", ("private text must not escape", "test"))
    graph_path.write_text(json.dumps({
        "nodes": [{"id": "n1"}, {"id": "n2"}],
        "hyperedges": [{"id": "e1"}],
    }), encoding="utf-8")
    snapshot = collect_storage_snapshot(
        db_path, graph_path, repo_sha="a" * 40,
        now=datetime(2026, 12, 9, tzinfo=timezone.utc),
    )
    assert snapshot["schema"] == "aether_storage_snapshot@1"
    assert snapshot["mode"] == "read_only"
    assert snapshot["repo_sha"] == "a" * 40
    assert snapshot["database"]["status"] == "available"
    assert snapshot["database"]["tables"]["episodes"] == 1
    assert snapshot["database"]["total_bytes"] >= snapshot["database"]["main_bytes"] > 0
    assert snapshot["graph"] == {
        "status": "available",
        "bytes": graph_path.stat().st_size,
        "nodes": 2,
        "hyperedges": 1,
    }
    assert "private text must not escape" not in json.dumps(snapshot)


def test_storage_snapshot_handles_missing_files_without_creating_them(tmp_path):
    db_path = tmp_path / "missing.db"
    graph_path = tmp_path / "missing.json"
    snapshot = collect_storage_snapshot(db_path, graph_path)
    assert snapshot["database"]["status"] == "unavailable"
    assert snapshot["graph"]["status"] == "unavailable"
    assert not db_path.exists()
    assert not graph_path.exists()


def test_storage_snapshot_bounds_graph_parsing(tmp_path, monkeypatch):
    graph_path = tmp_path / "large.json"
    graph_path.write_text(" " * (MAX_GRAPH_BYTES + 1), encoding="utf-8")
    snapshot = collect_storage_snapshot(tmp_path / "missing.db", graph_path)
    assert snapshot["graph"]["status"] == "too_large"
    assert snapshot["graph"]["nodes"] == 0



def test_nightly_storage_report_uses_post_compaction_checkpointed_snapshot():
    import inspect
    from aether.core.sleep_engine import sleep_cycle

    source = inspect.getsource(sleep_cycle)
    compact = source.index("compact_telemetry_reports")
    checkpoint = source.index("checkpoint()", compact)
    snapshot = source.index("collect_storage_snapshot()", checkpoint)
    persist = source.index('reflect(json.dumps(g7_storage_snapshot, sort_keys=True), "g7_storage_nightly_report")', snapshot)
    assert compact < checkpoint < snapshot < persist
