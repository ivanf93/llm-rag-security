from pathlib import Path
import yaml

BASE_DIR = Path(__file__).resolve().parent.parent

def load_config(mode):
    config_path = BASE_DIR / "config" / f"{mode}.yaml"

    if not config_path.exists():
        raise FileNotFoundError(f"Config not found: {config_path}")

    with open(config_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)
