# this was code file named update_docs.py to check readme.md files initially , it is named index.py later
import os
import re
import subprocess
import sys

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
README_PATH = os.path.join(ROOT_DIR, "README.md")
IGNORE_ITEMS = {".git", ".gitignore", "__pycache__", ".vscode", ".DS_Store"}


def get_branch_paths(branch_name):
    """Reads tracked file paths from a Git branch."""
    try:
        result = subprocess.run(
            ["git", "ls-tree", "-r", "--name-only", branch_name],
            cwd=ROOT_DIR,
            capture_output=True,
            text=True,
            check=True,
        )
        return [
            line.strip()
            for line in result.stdout.splitlines()
            if line.strip() and not any(part in IGNORE_ITEMS for part in line.split("/"))
        ]
    except subprocess.CalledProcessError:
        return None


def build_ascii_tree(paths, branch_label):
    """Builds an ASCII directory tree from file paths."""
    if paths is None:
        return f"python-drafts/ (branch: {branch_label})\n└── [Branch '{branch_label}' not found locally]"

    tree = {}
    for path in paths:
        current = tree
        for part in path.split("/"):
            current = current.setdefault(part, {})

    lines = [f"python-drafts/ (branch: {branch_label})"]

    def render(node, prefix=""):
        items = sorted(node.keys(), key=lambda k: (len(node[k]) == 0, k.lower()))
        for idx, name in enumerate(items):
            is_last = idx == len(items) - 1
            connector = "└── " if is_last else "├── "
            display_name = f"{name}/" if len(node[name]) > 0 else name
            lines.append(f"{prefix}{connector}{display_name}")

            if len(node[name]) > 0:
                extension = "    " if is_last else "│   "
                render(node[name], prefix + extension)

    render(tree)
    return "\n".join(lines)


def sync_readme_trees():
    """Updates README.md trees for GitHub."""
    if not os.path.exists(README_PATH):
        return False

    with open(README_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    draft_paths = get_branch_paths("draft") or get_branch_paths("origin/draft")
    main_paths = get_branch_paths("main") or get_branch_paths("origin/main")

    draft_tree = build_ascii_tree(draft_paths, "draft")
    main_tree = build_ascii_tree(main_paths, "main")

    content, d_count = re.subn(
        r"<!-- DRAFT_TREE_START -->.*?<!-- DRAFT_TREE_END -->",
        f"<!-- DRAFT_TREE_START -->\n```text\n{draft_tree}\n```\n<!-- DRAFT_TREE_END -->",
        content,
        flags=re.DOTALL,
    )
    content, m_count = re.subn(
        r"<!-- MAIN_TREE_START -->.*?<!-- MAIN_TREE_END -->",
        f"<!-- MAIN_TREE_START -->\n```text\n{main_tree}\n```\n<!-- MAIN_TREE_END -->",
        content,
        flags=re.DOTALL,
    )

    if d_count > 0 and m_count > 0:
        with open(README_PATH, "w", encoding="utf-8") as f:
            f.write(content)
        return True
    return False


def main():
    # 1. Silently keep README.md trees synced for GitHub
    updated = sync_readme_trees()

    # 2. Show full repository overview in terminal
    draft_paths = get_branch_paths("draft") or get_branch_paths("origin/draft")
    main_paths = get_branch_paths("main") or get_branch_paths("origin/main")

    print("\n" + "=" * 50)
    print("🐍 PYTHON-DRAFTS REPOSITORY OVERVIEW")
    print("=" * 50)
    print(build_ascii_tree(draft_paths, "draft"))
    print("-" * 50)
    print(build_ascii_tree(main_paths, "main"))
    print("=" * 50)
    if updated:
        print("🔄 README.md trees synced automatically for GitHub!")

    # 3. Interactive folder launcher
    folders = sorted([
        f for f in os.listdir(ROOT_DIR)
        if os.path.isdir(os.path.join(ROOT_DIR, f)) and f not in IGNORE_ITEMS
    ])

    print("\n📂 Available Folders:")
    for idx, folder in enumerate(folders, 1):
        print(f"  [{idx}] Open {folder}/")

    choice = input("\nSelect a folder number to launch its index.py (or Enter to exit): ").strip()
    if choice.isdigit() and 1 <= int(choice) <= len(folders):
        selected = folders[int(choice) - 1]
        sub_index = os.path.join(ROOT_DIR, selected, "index.py")
        if os.path.exists(sub_index):
            subprocess.run([sys.executable, sub_index])
        else:
            print(f"⚠️ No index.py found inside {selected}/ yet.")


if __name__ == "__main__":
    main()
