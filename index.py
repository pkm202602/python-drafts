"""Repository menu — list top-level folders and launch their index.py."""
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SKIP = {".git", ".github", "tools", "__pycache__", ".venv"}


def folders():
    return sorted(
        p for p in HERE.iterdir()
        if p.is_dir() and p.name not in SKIP and not p.name.startswith(".")
    )


def main() -> None:
    while True:
        items = folders()
        print(f"\n{HERE.name}/")
        for i, f in enumerate(items, 1):
            print(f"  {i}) {f.name}/")
        print("  q) quit")
        pick = input("> ").strip().lower()
        if pick == "q":
            break
        if pick.isdigit() and 1 <= int(pick) <= len(items):
            target = items[int(pick) - 1] / "index.py"
            if target.exists():
                subprocess.run([sys.executable, str(target)], check=False)
            else:
                print(f"No index.py in {items[int(pick) - 1].name}/")


if __name__ == "__main__":
    main()
