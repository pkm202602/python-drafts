# 🐍 python-drafts

Personal Python learning repository. Each folder has a `README.md` whose file
table is generated automatically, and an `index.py` menu that lists its scripts.

## 🌳 Current branch structure

<!-- TREE_START -->
<!-- TREE_END -->

## 🚀 Run

```bash
python index.py
```

## 🧰 How the docs stay in sync

`tools/sync_docs.py` rewrites only the text between the marker comments:

- `<!-- FILES_START --> … <!-- FILES_END -->` in each folder `README.md`
- `<!-- TREE_START --> … <!-- TREE_END -->` in this file

It runs automatically on every push (`.github/workflows/sync-docs.yml`) and can
also be run locally:

```bash
python tools/sync_docs.py --write
```
