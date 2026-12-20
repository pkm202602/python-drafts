# 📂 templates/ — Folder & Script Templates

> Boilerplate used when creating a new folder in this repository.

## 📝 Overview

Contains the two templates every new module starts from:

- `README_template.md` — copied to `<new-folder>/README.md`
- `index_template.py` — copied to `<new-folder>/index.py`

## 📄 Files in This Folder

<!-- FILES_START -->
<!-- FILES_END -->

## 🚀 How to use

1. Create the new folder.
2. Copy `README_template.md` → `<folder>/README.md` and fill in the placeholders.
3. Copy `index_template.py` → `<folder>/index.py` and edit the script list.

Or run `python templates/create_module.py <folder_name>` once that script is implemented.

## 📌 Notes

- The **Purpose** column above is filled by the sync bot from each `.py`
  file's first docstring line. Edit the docstring, not the table.
- Anything outside the `FILES_START` / `FILES_END` markers is yours; the bot
  never touches it.
