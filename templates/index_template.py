import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def launch():
    doc = HERE / "README.md"
    if doc.exists():
        print("\n" + "=" * 50)
        print(doc.read_text(encoding="utf-8").strip())
        print("=" * 50)

    scripts = sorted(
        p for p in HERE.glob("*.py")
        if p.name != "index.py" and not p.name.startswith("_")
    )

    if not scripts:
        print(f"\nNo runnable scripts found in {HERE.name}/ yet.")
        return

    print(f"\n📂 Available Scripts in {HERE.name}/:")
    for idx, script in enumerate(scripts, 1):
        print(f"  [{idx}] {script.name}")

    choice = input("\nSelect a script number to run (or press Enter to exit): ").strip()
    if choice.isdigit() and 1 <= int(choice) <= len(scripts):
        picked = scripts[int(choice) - 1]
        print(f"\n▶ Running {picked.name}...\n")
        subprocess.run([sys.executable, str(picked)], check=False)


if __name__ == "__main__":
    launch()

