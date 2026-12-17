import os, re, subprocess, sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
SKIP = {".git", ".gitignore", "__pycache__", ".vscode", ".DS_Store"}


def read_git_files(ref):
    try:
        raw = subprocess.check_output(["git", "ls-tree", "-r", "--name-only", ref], cwd=BASE, text=True)
        return [p for p in raw.splitlines() if p and not (set(p.split("/")) & SKIP)]
    except subprocess.CalledProcessError:
        return []


def make_combined_tree():
    root = {}
    for br in ("main", "draft"):
        paths = read_git_files(br) or read_git_files(f"origin/{br}")
        for rel in paths:
            node = root
            for part in rel.split("/"):
                node = node.setdefault(part, {"_br": set(), "_sub": {}})
                node["_br"].add(br)
                node = node["_sub"]

    lines = ["python-drafts/  [main & draft]"]

    def walk(mapping, pad=""):
        keys = sorted(mapping, key=lambda k: (not bool(mapping[k]["_sub"]), k.lower()))
        for idx, name in enumerate(keys):
            last = idx == len(keys) - 1
            sub = mapping[name]["_sub"]
            tags = ", ".join(b for b in ("main", "draft") if b in mapping[name]["_br"])
            label = f"{name}/" if sub else name
            lines.append(f"{pad}{'└── ' if last else '├── '}{label}  [{tags}]")
            if sub:
                walk(sub, pad + ("    " if last else "│   "))

    walk(root)
    return "\n".join(lines)


def write_readme(tree_str):
    doc = BASE / "README.md"
    if not doc.exists():
        return False
    body = doc.read_text(encoding="utf-8")
    block = f"<!-- REPO_TREE_START -->\n```text\n{tree_str}\n```\n<!-- REPO_TREE_END -->"
    updated, hits = re.subn(r"<!-- REPO_TREE_START -->.*?<!-- REPO_TREE_END -->", block, body, flags=re.S)
    if hits:
        doc.write_text(updated, encoding="utf-8")
    return bool(hits)

    # ... the change of your existing  menu code in index.py / index2.py ...
def launch():
    tree_str = make_combined_tree()
    synced = write_readme(tree_str)
    print("\n" + tree_str)
    if synced:
        print("\n[OK] README.md updated with full multi-branch tree.")

    if "--ci" in sys.argv:
        return

    dirs = sorted(d.name for d in BASE.iterdir() if d.is_dir() and d.name not in SKIP)
    # ... rest of your existing interactive menu code ...

    print("\nFolders:")
    for num, folder in enumerate(dirs, 1):
        print(f"  {num}. {folder}/")

    pick = input("\nEnter folder number to run its index.py (Enter to quit): ").strip()
    if pick.isdigit() and 1 <= int(pick) <= len(dirs):
        target = BASE / dirs[int(pick) - 1] / "index.py"
        if target.exists():
            subprocess.run([sys.executable, str(target)], check=False)
        else:
            print(f"No index.py found in {dirs[int(pick) - 1]}/")


if __name__ == "__main__":
    launch()
