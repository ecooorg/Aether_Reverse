#!/usr/bin/env python3
"""Atomically refresh Reverse's own and competing source-only project twins."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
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


def copy_peer(peer_root: Path, destination: Path) -> None:
    source = peer_root / "twin_genesis"
    manifest_path = source / "MANIFEST.json"
    if manifest_path.is_symlink() or not manifest_path.is_file():
        raise ValueError("peer_manifest_missing_or_unsafe")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    repository = manifest.get("repository")
    commit = manifest.get("source_commit")
    manifest_repository = manifest.get("repository") or manifest.get("source_repository")
    if (
        manifest.get("schema") != "arena-twin-manifest@1"
        or manifest_repository != "ecooorg/Aether_Genesis"
        or manifest.get("snapshot", "twin_genesis") != "twin_genesis"
    ):
        raise ValueError("peer_manifest_identity_mismatch")
    if not isinstance(commit, str) or len(commit) != 40:
        raise ValueError("peer_source_commit_invalid")
    files = []
    for row in manifest.get("files", []):
        rel = safe_relative(str(row.get("path", "")))
        src = source.joinpath(*rel.parts)
        if (
            src.is_symlink()
            or not src.is_file()
            or src.stat().st_size != row.get("bytes")
            or sha256(src) != row.get("sha256")
        ):
            raise ValueError(f"peer_file_integrity_failure:{rel}")
        files.append((rel.as_posix(), src))
    publish_snapshot("twin_genesis", repository, commit, files, destination)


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
    copy_peer(peer_root, root / "twin_genesis")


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
