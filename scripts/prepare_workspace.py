"""Create a standalone language-specific workspace."""
import argparse
import shutil
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--lang", choices=("pl", "en"), required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    dest = a.output.resolve()
    if dest.exists() or dest.is_relative_to(ROOT):
        p.error("Choose a new directory outside the template repository.")
    shutil.copytree(ROOT / a.lang, dest, ignore=shutil.ignore_patterns("examples"))
    for folder in ("assets", "scripts"):
        shutil.copytree(ROOT / folder, dest / folder, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__"))
    for name in ("session.yaml", "requirements.txt", "sklad-sekcji.example.yaml", ".gitignore"):
        shutil.copy2(ROOT / name, dest / name)
    print(dest)

if __name__ == "__main__":
    main()
