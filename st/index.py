#This is a comment

"""
ST-1 to ST-16

"""
"""Folder menu — lists the Python files in this folder and runs one."""
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def scripts():
    return sorted(p for p in HERE.glob("*.py") if p.name != "index.py")


def main() -> None:
    while True:
        items = scripts()
        print(f"\n{HERE.name}/")
        for i, s in enumerate(items, 1):
            print(f"  {i}) {s.name}")
        print("  q) quit")
        pick = input("> ").strip().lower()
        if pick == "q":
            break
        if pick.isdigit() and 1 <= int(pick) <= len(items):
            subprocess.run([sys.executable, str(items[int(pick) - 1])], check=False)


if __name__ == "__main__":
    main()
