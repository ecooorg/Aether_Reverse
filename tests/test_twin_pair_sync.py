from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest

from scripts.sync_twin_pair import copy_peer


def test_genesis_peer_twin_is_verified_before_copy(tmp_path: Path):
    peer = tmp_path / "peer" / "twin_genesis"
    peer.mkdir(parents=True)
    source = peer / "src/aether_genesis/evolution.py"
    source.parent.mkdir(parents=True)
    source.write_text("class Engine: pass\n", encoding="utf-8")
    data = source.read_bytes()
    manifest = {
        "repository": "ecooorg/Aether_Genesis", "source_commit": "b" * 40,
        "snapshot": "twin_genesis", "files": [{
            "path": "src/aether_genesis/evolution.py", "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
        }],
    }
    (peer / "MANIFEST.json").write_text(json.dumps(manifest), encoding="utf-8")
    destination = tmp_path / "repo/twin_genesis"
    copy_peer(tmp_path / "peer", destination)
    assert (destination / "src/aether_genesis/evolution.py").read_text() == source.read_text()


def test_tampered_genesis_peer_twin_is_rejected(tmp_path: Path):
    peer = tmp_path / "peer/twin_genesis"
    peer.mkdir(parents=True)
    source = peer / "module.py"
    source.write_text("safe = True\n", encoding="utf-8")
    manifest = {
        "repository": "ecooorg/Aether_Genesis", "source_commit": "b" * 40,
        "snapshot": "twin_genesis", "files": [{
            "path": "module.py", "bytes": source.stat().st_size, "sha256": "0" * 64,
        }],
    }
    (peer / "MANIFEST.json").write_text(json.dumps(manifest), encoding="utf-8")
    with pytest.raises(ValueError, match="peer_file_integrity_failure"):
        copy_peer(tmp_path / "peer", tmp_path / "out")
