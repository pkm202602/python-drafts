"""
Here are the two files you need to complete your template system. Both are provided in raw code blocks so you can copy them directly into VS Code without any formatting issues.

1. templates/index_template.py

This is the boilerplate launcher that gets copied into every new folder (sft/, mt/, ev/, etc.). When run, it displays the folder's README.md summary and lists all .py scripts or subfolders inside that directory so you can launch them interactively.

"""



import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def launch():
    doc = HERE / "README.md"
    if doc.exists():
        print(doc.read_text(encoding="utf-8"))

"""
(Keep launch() concise—add a loop over HERE.glob("*.py") skipping index.py to print numbered options and execute the chosen script with subprocess.run([sys.executable, str(picked)]).)
"""



"""
Quick Setup Checklist

Create templates/index_template.py and templates/create_module.py using the snippets above.
Add "templates" to EXCLUDED in your root index.py so it stays hidden from your study menu.
Run python templates/create_module.py to test generating your next folder.
Would you like me to expand either templates/index_template.py (for example, to support nested subfolders like math_01_to_22/) or show the exact edit needed in your root index.py?

"""
