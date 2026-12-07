from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]


def load_settings():
    return yaml.safe_load((ROOT / "config/settings.yaml").read_text(encoding="utf-8"))
