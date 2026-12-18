# index.py
"""

Create a generic templates/index.py version of this launcher so you can copy-paste it into any new folder (sft/, mt/, finance/, etc.)

Here is a generic, copy-paste-ready templates/index.py (python-drafts/templates/index.py) designed to work automatically in any folder (sft/, mt/, finance/, roots/, or nested lecture folders) without needing any edits after pasting.

Features Built Into templates/index.py

• Zero hardcoded names: Automatically detects the current folder name (os.path.basename(FOLDER_DIR)) and reads the folder's README.md title, status, and overview.
• Supports nested subfolders too: If a folder contains both .py scripts and sub-modules (like lecture_03_series/ having arithmetic_series/), it lists both in the menu and can launch sub-folder index.py files directly.
• Auto-extracts descriptions: Uses Python's ast module to safely pull the first line of each .py file's docstring without executing the file.
python
"""
"""
Generic Interactive Folder Menu Launcher (Template)
Path: python-drafts/templates/index.py

Copy this file into any module folder (e.g., sft/, mt/, finance/, roots/).
It automatically reads the folder's README.md overview and lists all Python
scripts and sub-folders so you can launch them from an interactive CLI menu.
"""

import ast
import os
import subprocess
import sys

FOLDER_DIR = os.path.dirname(os.path.abspath(__file__))
FOLDER_NAME = os.path.basename(FOLDER_DIR)
README_PATH = os.path.join(FOLDER_DIR, "README.md")

IGNORE_FILES = {"index.py", "__init__.py"}
IGNORE_DIRS = {"__pycache__", ".git", ".vscode", ".idea"}


def get_script_summary(filepath):
    """Safely extracts the first non-empty line of a .py file's docstring."""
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
    return "Python module script"


def display_readme_header():
    """Displays the folder's title, status, and overview from README.md."""
    print("\n" + "=" * 64)
    if not os.path.exists(README_PATH):
        print(f" 📂 FOLDER: {FOLDER_NAME}/")
        print("=" * 64)
        return

    with open(README_PATH, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f.readlines()]

    title_printed = False
    overview_printed = False

    for line in lines:
        if not title_printed and line.startswith("# "):
            print(f" 📂 {line[2:]}")
            print("=" * 64)
            title_printed = True
        elif line.startswith("**Status:**") or line.startswith("> "):
            print(f" {line.replace('**', '').lstrip('> ')}")
        elif (
            title_printed
            and not overview_printed
            and line
            and not line.startswith(("#", "---", "|", "-", "*", "`"))
        ):
            print(f"\n {line}")
            overview_printed = True
            break

    if not title_printed:
        print(f" 📂 FOLDER: {FOLDER_NAME}/")
        print("=" * 64)
    else:
        print("-" * 64)


def scan_folder_items():
    """Finds all runnable .py scripts and subfolders in the current directory."""
    scripts = sorted([
        f
        for f in os.listdir(FOLDER_DIR)
        if os.path.isfile(os.path.join(FOLDER_DIR, f))
        and f.endswith(".py")
        and f not in IGNORE_FILES
    ])

    subfolders = sorted([
        d
        for d in os.listdir(FOLDER_DIR)
        if os.path.isdir(os.path.join(FOLDER_DIR, d))
        and d not in IGNORE_DIRS
        and not d.startswith(".")
    ])

    return scripts, subfolders


def main():
    while True:
        display_readme_header()
        scripts, subfolders = scan_folder_items()

        if not scripts and not subfolders:
            print(f" ⚠ No runnable scripts or subfolders found in {FOLDER_NAME}/ yet.")
            print("=" * 64)
            break

        menu_items = []

        if subfolders:
            print(f" 📁 Subfolders in {FOLDER_NAME}/:\n")
            for folder in subfolders:
                idx = len(menu_items) + 1
                menu_items.append(("folder", folder))
                sub_index = os.path.join(FOLDER_DIR, folder, "index.py")
                status = "Has index.py launcher" if os.path.exists(sub_index) else "No index.py yet"
                print(f"  [{idx}] {folder}/  ({status})")
            print()

        if scripts:
            print(f" 📄 Scripts in {FOLDER_NAME}/:\n")
            for script in scripts:
                idx = len(menu_items) + 1
                menu_items.append(("script", script))
                summary = get_script_summary(os.path.join(FOLDER_DIR, script))
                print(f"  [{idx}] {script}")
                print(f"      └─ {summary}")

        print("\n  [0] Back / Exit")
        print("=" * 64)

        choice = input("\n Select an option number (or Enter to exit): ").strip()

        if choice in ("0", ""):
            print(f"Exiting {FOLDER_NAME}/ launcher.")
            break

        if choice.isdigit() and 1 <= int(choice) <= len(menu_items):
            item_type, item_name = menu_items[int(choice) - 1]

            if item_type == "script":
                script_path = os.path.join(FOLDER_DIR, item_name)
                print(f"\n🚀 Running {item_name}...\n")
                subprocess.run([sys.executable, script_path])

            elif item_type == "folder":
                sub_index = os.path.join(FOLDER_DIR, item_name, "index.py")
                if os.path.exists(sub_index):
                    subprocess.run([sys.executable, sub_index])
                else:
                    print(f"\n⚠ No index.py found inside {item_name}/ yet.")
        else:
            print("\n[!] Invalid option. Please enter a valid number.")


if __name__ == "__main__":
    main()



"""


Quick Setup Checklist for New Folders

Whenever you start a new folder (e.g., sft/ or finance/), copy both template files into it:

bash
cp templates/README.md templates/index.py sft/
be carefull in using code.

You only ever need to edit sft/README.md—sft/index.py will adapt automatically.
Would you like me to:
Show you how to exclude "templates" from your root python-drafts/index.py menu so it doesn't show up as a study folderReview and clean up your root_combined_v4_fractions.py script next


"""

"""

"""


