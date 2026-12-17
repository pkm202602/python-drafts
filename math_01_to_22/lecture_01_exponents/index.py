
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKIP = {"__pycache__", ".git", ".gitignore", ".vscode", ".DS_Store"}

def show_readme():
    readme = HERE / "README.md"
    if readme.exists():
        print("\n" + "=" * 55)
        print(readme.read_text(encoding="utf-8").strip())
        print("=" * 55)

def get_menu_items():
    items = []
    for entry in sorted(HERE.iterdir(), key=lambda p: (p.is_file(), p.name.lower())):
        if entry.name in SKIP or entry.name.startswith("."):
            continue
        if entry.is_dir():
            sub_index = entry / "index.py"
            if sub_index.exists():
                items.append((f"📁 {entry.name}/", sub_index))
        elif entry.suffix == ".py" and entry.name != "index.py":
            items.append((f"🐍 {entry.name}", entry))
    return items

def main():
    while True:
        show_readme()
        items = get_menu_items()

        print(f"\n📂 Location: {HERE.name}/")
        if not items:
            print("  (No runnable scripts or subfolders found yet.)")
            break

        for idx, (label, _) in enumerate(items, 1):
            print(f"  [{idx}] {label}")
        print("  [0] Back / Exit")

        choice = input("\nSelect an option number: ").strip()
        if choice == "0" or choice == "":
            break
        if choice.isdigit() and 1 <= int(choice) <= len(items):
            label, target = items[int(choice) - 1]
            print(f"\n▶ Running {label}...\n" + "-" * 40)
            subprocess.run([sys.executable, str(target)], check=False)
            print("-" * 40)
            input("Press Enter to return to menu...")
        else:
            print("Invalid selection. Try again.")

if __name__ == "__main__":
    main()

# math_01_to_22/lecture_01_exponents/index.py 


