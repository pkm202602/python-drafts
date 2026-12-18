# index.py
"""

Write an index.py menu launcher specifically for your roots/ folder following your templates/README.md convention

Here is a clean, ready-to-use index.py menu launcher for your roots/ folder (python-drafts/miscellaneous/roots/index.py).
It follows your repository's exact convention:
• Reads and summarizes roots/README.md right inside the terminal.
• Auto-detects every .py script in roots/ (excluding index.py) and pulls its module docstring description automatically so you never have to hardcode filenames when adding v4 or future scripts.
• Launches whichever script you select using subprocess and returns cleanly to the menu afterward.
python
"""
"""
Interactive Folder Menu Launcher for roots/
Path: python-drafts/miscellaneous/roots/index.py

Displays the folder's README.md overview and dynamically lists all root
scripts in this directory so you can run any version directly from the CLI.
"""

import ast
import os
import subprocess
import sys

FOLDER_DIR = os.path.dirname(os.path.abspath(__file__))
README_PATH = os.path.join(FOLDER_DIR, "README.md")
IGNORE_FILES = {"index.py", "__init__.py"}


def get_script_summary(filepath):
    """Extracts the first line of a Python file's top docstring."""
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            tree = ast.parse(f.read(), filename=filepath)
        doc = ast.get_docstring(tree)
        if doc:
            for line in doc.splitlines():
                clean_line = line.strip()
                if clean_line:
                    return clean_line
    except Exception:
        pass
    return "Step-by-step manual root script"


def display_readme_header():
    """Prints the title and overview from roots/README.md if present."""
    if not os.path.exists(README_PATH):
        print("📂 FOLDER: roots/")
        return

    with open(README_PATH, "r", encoding="utf-8") as f:
        lines = f.readlines()

    print("\n" + "=" * 64)
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("# "):
            print(f" 📂 {stripped[2:]}")
            print("=" * 64)
        elif stripped.startswith("> "):
            print(f" {stripped[2:]}")
        elif stripped and not stripped.startswith(("#", "---", "|")):
            print(f"\n {stripped}")
            break
    print("-" * 64)


def get_available_scripts():
    """Returns a sorted list of .py scripts in the current folder."""
    scripts = [
        f
        for f in os.listdir(FOLDER_DIR)
        if f.endswith(".py") and f not in IGNORE_FILES
    ]
    return sorted(scripts)


def main():
    while True:
        display_readme_header()
        scripts = get_available_scripts()

        if not scripts:
            print(" ⚠ No Python scripts found in this folder yet.")
            break

        print(" 📄 Available Scripts in roots/:\n")
        for idx, script in enumerate(scripts, 1):
            full_path = os.path.join(FOLDER_DIR, script)
            summary = get_script_summary(full_path)
            print(f"  [{idx}] {script}")
            print(f"      └─ {summary}")

        print("\n  [0] Exit")
        print("=" * 64)

        choice = input("\n Select a script number to run (or 0 to exit): ").strip()

        if choice == "0" or choice == "":
            print("Exiting roots/ launcher. Goodbye!")
            break

        if choice.isdigit() and 1 <= int(choice) <= len(scripts):
            selected_script = scripts[int(choice) - 1]
            script_path = os.path.join(FOLDER_DIR, selected_script)
            print(f"\n🚀 Launching {selected_script}...\n")
            subprocess.run([sys.executable, script_path])
        else:
            print("\n[!] Invalid selection. Please enter a valid number.")


if __name__ == "__main__":
    main()


"""

How It Integrates With Your Root index.py

When you run your main repository index.py from python-drafts/ and select miscellaneous/ (or once you move roots/ into math_01_to_22/), this roots/index.py will automatically appear as a runnable folder launcher without needing any manual updates as you add root_combined_v4_fractions.py.
Would you like me to:
Create a generic templates/index.py version of this launcher so you can copy-paste it into any new folder (sft/, mt/, finance/, etc.)Review and clean up your root_combined_v4_fractions.py script next

"""

"""

Create a generic templates/index.py version of this launcher so you can copy-paste it into any new folder (sft/, mt/, finance/, etc.)

Here is a generic, copy-paste-ready templates/index.py (python-drafts/templates/index.py) designed to work automatically in any folder (sft/, mt/, finance/, roots/, or nested lecture folders) without needing any edits after pasting.

Features Built Into templates/index.py

• Zero hardcoded names: Automatically detects the current folder name (os.path.basename(FOLDER_DIR)) and reads the folder's README.md title, status, and overview.
• Supports nested subfolders too: If a folder contains both .py scripts and sub-modules (like lecture_03_series/ having arithmetic_series/), it lists both in the menu and can launch sub-folder index.py files directly.
• Auto-extracts descriptions: Uses Python's ast module to safely pull the first line of each .py file's docstring without executing the file.
"""


