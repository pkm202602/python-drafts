# 🐍 python-drafts

Personal Python learning repository. Each folder has a `README.md` whose file
table is generated automatically, and an `index.py` menu that lists its scripts.

## 🌳 Current branch structure

<!-- TREE_START -->
```text
python-drafts/ (branch: 8-11-19-12-2026)
├── st/
│   ├── index.py
│   ├── README.md
│   ├── st_16.py
│   └── st_16_tracking.py
├── templates/
│   ├── index_template.py
│   └── README_template.md
├── tools/
│   └── sync_docs.py
├── index.py
└── README.md
```
<!-- TREE_END -->

## 🚀 Run

```bash
python index.py
```

## 🧰 How the docs stay in sync

`tools/sync_docs.py` rewrites only the text between the marker comments:

- `<!-- FILES_START -->
| File | Purpose |
|---|---|
| st/ | folder |
| templates/ | folder |
| tools/ | folder |
| `index.py` | Repository menu — list top-level folders and launch their index.py. |
| `README.md` | — |
<!-- FILES_END -->` in each folder `README.md`
- `<!-- TREE_START -->
```text
python-drafts/ (branch: 8-11-19-12-2026)
├── st/
│   ├── index.py
│   ├── README.md
│   ├── st_16.py
│   └── st_16_tracking.py
├── templates/
│   ├── index_template.py
│   └── README_template.md
├── tools/
│   └── sync_docs.py
├── index.py
└── README.md
```
<!-- TREE_END -->` in this file

It runs automatically on every push (`.github/workflows/sync-docs.yml`) and can
also be run locally:

```bash
python tools/sync_docs.py --write
```
