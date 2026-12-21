"""Size limits of the project (owner decision 2026-12-21): at a limit evolution pauses and waits for the owner.

* ``src_mb``: the tracked files under ``src/`` (3 MB).
* ``repo_mb``: all tracked files of the repository (code, documents, configs; no ``.git``, no ``data/``) (20 MB).
* ``data_repo_mb``: the private ``ecooorg/Aether-data`` as GitHub reports it (200 MB); checked when a token is given.

The owner raises a number in ``aether/config/size_limits.json`` to continue. ``python -m aether.core.size_limits`` prints
the status and exits 3 when evolution must pause.
"""

import json
import os
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONFIG = ROOT / "aether/config/size_limits.json"
MB = 1024 * 1024
DATA_REPOSITORY = "ecooorg/Aether-data"
TITLE = "Aether paused: a size limit was reached"


def limits(path=CONFIG):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        data = {}
    return {key: float(data.get(key, default)) for key, default in (("src_mb", 3), ("repo_mb", 20), ("data_repo_mb", 200))}


def tracked_bytes(root=ROOT, prefix=None, skip=("data/",)):
    out = subprocess.run(["git", "ls-files", "-z"], cwd=root, capture_output=True, check=False).stdout.decode("utf-8", "replace")
    total = 0
    for name in out.split("\0"):
        if not name or (prefix and not name.startswith(prefix)) or name.startswith(skip):
            continue
        try:
            total += (Path(root) / name).stat().st_size
        except OSError:
            continue
    return total


def data_repo_mb(token):
    request = urllib.request.Request(f"https://api.github.com/repos/{DATA_REPOSITORY}",
                                     headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"})
    try:
        with urllib.request.urlopen(request, timeout=20) as response:  # noqa: S310 - fixed https host
            return json.load(response)["size"] / 1024
    except Exception:  # noqa: BLE001 - an unreadable size never pauses by itself
        return None


def status(root=ROOT, token=None, config=CONFIG):
    cap = limits(config)
    seen = {"src_mb": tracked_bytes(root, "src/", ()) / MB, "repo_mb": tracked_bytes(root) / MB}
    token = token if token is not None else os.environ.get("ECOOORG_DATA_TOKEN", "")
    if token:
        size = data_repo_mb(token)
        if size is not None:
            seen["data_repo_mb"] = size
    reasons = [f"{key} {value:.1f} MB >= {cap[key]:g} MB" for key, value in seen.items() if value >= cap[key]]
    return {"paused": bool(reasons), "reasons": reasons, "sizes_mb": {k: round(v, 2) for k, v in seen.items()}, "limits_mb": cap}


def notify_once(state, repo=None):
    """One issue mentioning the owner per pause (an open issue with the same title is not repeated)."""
    repo = repo or os.environ.get("GITHUB_REPOSITORY", "")
    if not repo or not state.get("paused"):
        return False
    listing = subprocess.run(["gh", "api", f"repos/{repo}/issues?state=open&per_page=50", "--jq", ".[].title"],
                             capture_output=True, text=True, timeout=30, check=False)
    if TITLE in listing.stdout.splitlines():
        return False
    body = ("@ecooorg Evolution is paused: " + "; ".join(state["reasons"]) + ". Raise the number in "
            "aether/config/size_limits.json (or clean up) to continue; nothing resumes without that.")
    done = subprocess.run(["gh", "api", "-X", "POST", f"repos/{repo}/issues", "-f", f"title={TITLE}", "-f", f"body={body}"],
                          capture_output=True, text=True, timeout=30, check=False)
    return done.returncode == 0


if __name__ == "__main__":
    result = status()
    print(json.dumps(result))
    if result["paused"]:
        notify_once(result)
    sys.exit(3 if result["paused"] else 0)
