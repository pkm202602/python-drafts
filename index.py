import re
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
EXCLUDED = {".git", ".github", ".gitignore", "__pycache__", ".vscode", ".DS_Store"}


def fetch_branch_paths(branch):
    for ref in (branch, f"origin/{branch}"):
        try:
            out = subprocess.check_output(
                ["git", "ls-tree", "-r", "--name-only", ref],
                cwd=BASE_DIR,
                text=True,
                stderr=subprocess.DEVNULL,
            )
            return [
                line.strip()
                for line in out.splitlines()
                if line.strip() and not (set(line.split("/")) & EXCLUDED)
            ]
        except subprocess.CalledProcessError:
            continue
    return []


def build_unified_tree():
    tree = {}
    for br in ("main", "draft"):
        for filepath in fetch_branch_paths(br):
            cursor = tree
            for segment in filepath.split("/"):
                node = cursor.setdefault(segment, {"branches": set(), "children": {}})
                node["branches"].add(br)
                cursor = node["children"]

    output = ["python-drafts/  [main & draft]"]

    def render_level(nodes, prefix=""):
        ordered = sorted(
            nodes.keys(),
            key=lambda name: (not bool(nodes[name]["children"]), name.lower()),
        )
        for index, name in enumerate(ordered):
            is_last = index == len(ordered) - 1
            children = nodes[name]["children"]
            active_in = ", ".join(
                b for b in ("main", "draft") if b in nodes[name]["branches"]
            )
            title = f"{name}/" if children else name
            branch_char = "└── " if is_last else "├── "
            output.append(f"{prefix}{branch_char}{title}  [{active_in}]")
            if children:
                next_prefix = prefix + ("    " if is_last else "│   ")
                render_level(children, next_prefix)

    render_level(tree)
    return "\n".join(output)


def update_readme_file(tree_text):
    readme_file = BASE_DIR / "README.md"
    if not readme_file.exists():
        return False

    original = readme_file.read_text(encoding="utf-8")
    replacement = (
        "<!-- REPO_TREE_START -->\n"
        "```text\n"
        f"{tree_text}\n"
        "```\n"
        "<!-- REPO_TREE_END -->"
    )
    updated, count = re.subn(
        r"<!-- REPO_TREE_START -->.*?<!-- REPO_TREE_END -->",
        replacement,
        original,
        flags=re.DOTALL,
    )
    if count > 0:
        readme_file.write_text(updated, encoding="utf-8")
        return True
    return False


def main():
    full_tree = build_unified_tree()
    synced = update_readme_file(full_tree)

    print("\n" + full_tree)
    if synced:
        print("\n[OK] README.md synced with full multi-branch tree.")

    if "--ci" in sys.argv:
        return

    folders = sorted(
        entry.name
        for entry in BASE_DIR.iterdir()
        if entry.is_dir() and entry.name not in EXCLUDED
    )

    print("\nAvailable Folders:")
    for idx, folder in enumerate(folders, 1):
        print(f"  [{idx}] {folder}/")

    selection = input("\nSelect folder number to open (or press Enter to exit): ").strip()
    if selection.isdigit() and 1 <= int(selection) <= len(folders):
        chosen = folders[int(selection) - 1]
        entry_script = BASE_DIR / chosen / "index.py"
        if entry_script.exists():
            subprocess.run([sys.executable, str(entry_script)], check=False)
        else:
            print(f"No index.py found inside {chosen}/ yet.")


if __name__ == "__main__":
    main()


