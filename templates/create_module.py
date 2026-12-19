
# templates/create_module.py
"""
2. templates/create_module.py

Save this generator script inside templates/ and run python templates/create_module.py from your repo root whenever you want to create a new module folder (sft, mt, ct, etc.).
"""






from pathlib import Path

TPL_DIR = Path(__file__).resolve().parent
REPO_DIR = TPL_DIR.parent


def scaffold():
    slug = input("Folder slug (e.g. sft): ").strip().lower()
    heading = input("Full title (e.g. Subject Final Test): ").strip()
    state = input("Status [Upcoming]: ").strip() or "Upcoming"
    summary = input("Short overview: ").strip()

    dest = REPO_DIR / slug
    dest.mkdir(exist_ok=True)






""" 
(Extend scaffold() by reading README_template.md, replacing {{FOLDER_NAME}}, {{FULL_TITLE}}, {{STATUS}}, and {{OVERVIEW_TEXT}} via .replace(), writing the result to dest / "README.md", and copying index_template.py to dest / "index.py" with shutil.copyfile.)

Quick Setup Checklist

1. Create templates/index_template.py and templates/create_module.py using the snippets above.
2. Add "templates" to EXCLUDED in your root index.py so it stays hidden from your study menu.
3. Run python templates/create_module.py to test generating your next folder.
Would you like me to expand either templates/index_template.py (for example, to support nested subfolders like math_01_to_22/) or show the exact edit needed in your root index.py?

"""

