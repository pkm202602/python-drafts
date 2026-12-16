# this is code file to check readme.md files initially , it will be name index.py later
import os
import re
import subprocess

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
README_PATH = os.path.join(ROOT_DIR, "README.md")

# Files/folders to hide from the ASCII tree
IGNORE_ITEMS = {".git", ".gitignore", "__pycache__", ".vscode", ".DS_Store"}


def get_branch_paths(branch_name):
    """Reads all tracked file paths from a local Git branch."""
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
    """Converts a list of file paths into a clean ASCII directory tree."""
    if paths is None:
        return f"python-drafts/ (branch: {branch_label})\n└── [Branch '{branch_label}' not found locally]"

    tree = {}
    for path in paths:
        parts = path.split("/")
        current = tree
        for part in parts:
            current = current.setdefault(part, {})

    lines = [f"python-drafts/ (branch: {branch_label})"]

    def render(node, prefix=""):
        # Sort folders first, then files alphabetically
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


def update_readme():
    if not os.path.exists(README_PATH):
        print("❌ README.md not found in the root folder.")
        return

    with open(README_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    # Fetch latest remote branch info if available (fails silently if offline)
    subprocess.run(["git", "fetch", "--all", "--quiet"], cwd=ROOT_DIR)

    # Try local branch first, fallback to origin/branch
    draft_paths = get_branch_paths("draft") or get_branch_paths("origin/draft")
    main_paths = get_branch_paths("main") or get_branch_paths("origin/main")

    draft_tree = build_ascii_tree(draft_paths, "draft")
    main_tree = build_ascii_tree(main_paths, "main")

    # Replace content between marker tags
    content, draft_count = re.subn(
        r"<!-- DRAFT_TREE_START -->.*?<!-- DRAFT_TREE_END -->",
        f"<!-- DRAFT_TREE_START -->\n```text\n{draft_tree}\n```\n<!-- DRAFT_TREE_END -->",
        content,
        flags=re.DOTALL,
    )

    content, main_count = re.subn(
        r"<!-- MAIN_TREE_START -->.*?<!-- MAIN_TREE_END -->",
        f"<!-- MAIN_TREE_START -->\n```text\n{main_tree}\n```\n<!-- MAIN_TREE_END -->",
        content,
        flags=re.DOTALL,
    )

    if draft_count == 0 or main_count == 0:
        print("⚠️ Marker tags missing in README.md! Add the START/END comment markers first.")
        return

    with open(README_PATH, "w", encoding="utf-8") as f:
        f.write(content)

    print("✅ README.md successfully updated with the latest 'draft' and 'main' trees!")


if __name__ == "__main__":
    update_readme()
