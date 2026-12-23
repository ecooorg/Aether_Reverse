#!/usr/bin/env python3
"""Atomically refresh Reverse's own and competing source-only project twins."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
MAX_TWIN_BYTES = 20 * 1024 * 1024


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def safe_relative(value: str) -> PurePosixPath:
    path = PurePosixPath(value)
    if path.is_absolute() or not path.parts or any(part in {"", ".", ".."} for part in path.parts):
        raise ValueError("unsafe_snapshot_path")
    return path


def publish_snapshot(
    name: str,
    repository: str,
    commit: str,
    files: list[tuple[str, Path]],
    destination: Path,
) -> None:
    temporary = Path(tempfile.mkdtemp(prefix=f".{name}-", dir=destination.parent))
    backup = destination.with_name(destination.name + ".previous")
    try:
        rows, total = [], 0
        for relative, source in files:
            rel = safe_relative(relative)
            if source.is_symlink() or not source.is_file():
                raise ValueError(f"missing_or_unsafe_source:{relative}")
            target = temporary.joinpath(*rel.parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
            data = target.read_bytes()
            total += len(data)
            rows.append({
                "path": rel.as_posix(),
                "bytes": len(data),
                "sha256": hashlib.sha256(data).hexdigest(),
            })
        if not rows or total > MAX_TWIN_BYTES:
            raise ValueError("empty_or_oversized_twin")
        manifest = {
            "schema": "arena-twin-manifest@1", "repository": repository,
            "source_commit": commit, "snapshot": name, "total_bytes": total, "files": rows,
        }
        manifest_text = json.dumps(manifest, indent=2, sort_keys=True) + "\n"
        (temporary / "MANIFEST.json").write_text(manifest_text, encoding="utf-8")
        (temporary / "README.md").write_text(
            f"# {name}\n\nPinned source-only snapshot of {repository} at {commit}. "
            "No Git history, CI, credentials, or private data. "
            "Candidate execution must use disposable sandboxes.\n",
            encoding="utf-8",
        )
        if backup.exists():
            shutil.rmtree(backup)
        if destination.exists():
            os.replace(destination, backup)
        os.replace(temporary, destination)
        if backup.exists():
            shutil.rmtree(backup)
    except Exception:
        shutil.rmtree(temporary, ignore_errors=True)
        if backup.exists() and not destination.exists():
            os.replace(backup, destination)
        raise


def copy_peer(peer_root: Path, destination: Path, peer_commit: str) -> None:
    own_files = [
        ("scripts/native_arena.py", peer_root / "scripts/native_arena.py"),
        ("scripts/twin_apply.py", peer_root / "scripts/twin_apply.py"),
    ]
    for source in sorted((peer_root / "src/aether_genesis").rglob("*.py")):
        if "__pycache__" not in source.parts:
            own_files.append((source.relative_to(peer_root).as_posix(), source))
    publish_snapshot(
        "twin_genesis", "ecooorg/Aether_Genesis", peer_commit,
        own_files, destination,
    )


def sync(root: Path, peer_root: Path) -> None:
    commit = os.environ.get("GITHUB_SHA", "")
    if len(commit) != 40:
        raise ValueError("GITHUB_SHA_missing_or_invalid")
    own_files = [("scripts/twin_apply.py", root / "scripts/twin_apply.py")]
    for source in sorted((root / "aether").rglob("*.py")):
        if "__pycache__" not in source.parts:
            own_files.append((source.relative_to(root).as_posix(), source))
    publish_snapshot(
        "twin_revers", "ecooorg/Aether_Reverse", commit, own_files,
        root / "twin_revers",
    )
    peer_commit = subprocess.check_output(
        ["git", "-C", str(peer_root), "rev-parse", "HEAD"], text=True,
    ).strip()
    copy_peer(peer_root, root / "twin_genesis", peer_commit)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--peer-root", type=Path, required=True)
    args = parser.parse_args()
    sync(args.root.resolve(), args.peer_root.resolve())
    print(json.dumps(
        {"status": "synced", "twins": ["twin_genesis", "twin_revers"]},
        sort_keys=True,
    ))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
