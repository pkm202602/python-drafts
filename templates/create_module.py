
# templates/create_module.py
"""
2. templates/create_module.py

Save this generator script inside templates/ and run python templates/create_module.py from your repo root whenever you want to create a new module folder (sft, mt, ct, etc.).
"""




import shutil
from pathlib import Path

BASE = Path(__file__).resolve().parent

def build():
    name = input("Folder: ").strip().lower()
    title = input("Title: ").strip()
    out = BASE.parent / name
    out.mkdir(exist_ok=True)
    text = (BASE / "README_template.md").read_text(encoding="utf-8")
    for k, v in [("{{FOLDER_NAME}}", name), ("{{FULL_TITLE}}", title), ("{{STATUS}}", "Upcoming"), ("{{OVERVIEW_TEXT}}", "Module scripts.")]:
        text = text.replace(k, v)
    (out / "README.md").write_text(text, encoding="utf-8")
    shutil.copyfile(BASE / "index_template.py", out / "index.py")

if __name__ == "__main__":
    build()






""" 
(Extend scaffold() by reading README_template.md, replacing {{FOLDER_NAME}}, {{FULL_TITLE}}, {{STATUS}}, and {{OVERVIEW_TEXT}} via .replace(), writing the result to dest / "README.md", and copying index_template.py to dest / "index.py" with shutil.copyfile.)

Quick Setup Checklist

1. Create templates/index_template.py and templates/create_module.py using the snippets above.
2. Add "templates" to EXCLUDED in your root index.py so it stays hidden from your study menu.
3. Run python templates/create_module.py to test generating your next folder.
Would you like me to expand either templates/index_template.py (for example, to support nested subfolders like math_01_to_22/) or show the exact edit needed in your root index.py?

"""

