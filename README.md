
# 🐍 python-drafts

Welcome to my personal Python learning repository! This space contains my step-by-step practice scripts, math lecture rule implementations, and everyday tracking tools as I build my programming skills.

---

## 🌳 Branch Overview & Folder Trees

This repository uses two main branches so I can experiment freely without breaking finished work:
* **[`draft` branch](https://github.com/pkm202602/python-drafts/tree/draft)** – Active workspace for writing new scripts, testing math rules, and organizing upcoming folders.
* **[`main` branch](https://github.com/pkm202602/python-drafts/tree/main/)** – Stable branch containing completed, verified, and documented folders merged from `draft`.

### 🚧 `draft` Branch Structure (Active Workspace)
<!-- DRAFT_TREE_START -->
```text
python-drafts/ (branch: draft)
├── README.md
├── index.py
├── update_docs.py
├── st/                             # [Full Name : Subject Test] (Active)
│   ├── README.md
│   ├── index.py
│   ├── st_16.py
│   └── st_16_tracking.py
├── math_01_to_22/                  # Mathematics Lectures 01–22 (In Progress)
│   ├── README.md
│   ├── index.py
│   ├── lecture_01_exponents/
│   │   ├── README.md
│   │   ├── rule_01.py
│   │   ├── rule_02.py
│   │   ├── rule_03.py
│   │   ├── rule_04.py
│   │   ├── rule_05.py
│   │   ├── rule_06.py
│   │   └── exponents.py
│   ├── lecture_02_logarithms/
│   │   ├── README.md
│   │   └── logarithms.py
│   └── lecture_03_series/
│       ├── README.md
│       ├── arithmetic_series/
│       └── geometric_series/
├── sft/                            # [Full Name : Subject Final Test] (Upcoming)
│   └── .gitkeep
├── mt/                             # [Full Name : Model Test] (Upcoming)
│   └── .gitkeep
├── mt_w/                           # [Full Name : Monthly Test-Written] (Upcoming)
│   └── .gitkeep
├── ev/                             # [Full Name : Evaluation Test] (Upcoming)
│   └── .gitkeep
├── at/                             # [Full Name : Assignment Test] (Upcoming)
│   └── .gitkeep
├── ct/                             # [Full Name : Class Test] (Upcoming)
│   └── .gitkeep
└── w/                              # [Full Name : Written (final-200/100 each)] (Upcoming)
    └── .gitkeep
```
<!-- DRAFT_TREE_END -->

### ✅ `main` Branch Structure (Completed & Verified)
<!-- MAIN_TREE_START -->
```text
python-drafts/ (branch: main)
├── README.md
└── st/                             # [Full Name : Subject Test]
    ├── README.md
    ├── index.py
    ├── st_16.py
    └── st_16_tracking.py
```
<!-- MAIN_TREE_END -->

---

## 📁 Folder Directory

Here is a quick guide to the folders in this repository:

* **`st/`** – **[Full Name : Subject Test]** *(Active)* — Includes `index.py` menu launcher and tracking scripts (`st_16.py`, `st_16_tracking.py`).
* **`math_01_to_22/`** – *(In Progress)* Python implementations of mathematical rules and formulas across 22 lectures, with an interactive `index.py` launcher.
* **`sft/`** – *(Upcoming)* **[Full Name : Subject Final Test]** — Scripts and tracking modules (`sft_01.py`, `sft_01_tracking.py`, etc.).
* **`mt/`** – *(Upcoming)* **[Full Name : Model Test]**
* **`mt_w/`** – *(Upcoming)* **[Full Name : Monthly Test-Written]**
* **`ev/`** – *(Upcoming)* **[Full Name : Evaluation Test]**
* **`at/`** – *(Upcoming)* **[Full Name : Assignment Test]**
* **`ct/`** – *(Upcoming)* **[Full Name : Class Test]**
* **`w/`** – *(Upcoming)* **[Full Name : Written (final-200/100 each)]**
* **`finance/`** *(Name TBD)* –  *(Upcoming)*  [**daily calculations**] ,Everyday scripts for `monthly_cost.py`, `debit_credit.py`, and `monthly_saving.py`.
*
---

## 📐 Math Lectures Progress (`math_01_to_22/`)

Tracking my long-term progress through core math concepts and rule implementations:

- [ ] **Lecture 01 (`lecture_01_exponents/`):** Exponents (`rule_01.py` – `rule_06.py`, `exponents.py`)
- [ ] **Lecture 02 (`lecture_02_logarithms/`):** Logarithms (`rule_01.py` – `rule_08.py`, `logarithms.py`)
- [ ] **Lecture 03 (`lecture_03_series/`):** Series (`arithmetic_series/`, `geometric_series/`, `series.py`)
- [ ] **Lecture 04 (`lecture_04_formulas/`):** Formulas Part 1 (`rule_01.py` – `rule_10.py`, `formulas.py`)
- [ ] **Lecture 05 (`lecture_05_formulas/`):** Formulas Part 2 (`rule_01.py` – `rule_02.py`, ...)
- [ ] **Lecture 06 (`lecture_06_formulas/`):** Formulas Part 3
- [ ] **Lectures 07–22:** *To be added as I progress*

---

## 🚀 How to Run Any Folder

Each main folder contains an interactive `index.py` menu script that displays the folder's `README.md` summary and lets you run any Python file directly in your terminal or VS Code:

```bash
cd st
python index.py
```

---

## 🛠️ Workflow & Conventions

* **Naming Convention:** All folders and Python files use lowercase `snake_case` (e.g., `lecture_01_exponents/rule_01.py`) for cross-platform compatibility and clean Python imports.
* **Version History:** Instead of creating duplicate files like `_v2.py` or `_v3.py`, each script is updated in place and tracked via Git commit history on the `draft` branch.
* **Publishing:** Once a lecture or folder is complete and tested on `draft`, it is merged into `main` via a Pull Request.
* In this context, TBD stands for "To Be Determined." means not finalized name and being used as a temporary placeholder while the project is still upcoming. 

## 🏷️ Version History & Changelog

| Version | Date | Branch | Summary of Changes |
| :---    | :---  | :---  | :---    |
| **v0.3** | 2026-12-16 | `draft` | Added `math_01_to_22` structure and auto-syncing `index.py`. |
| **v0.2** | 2026-12-15 | `draft` | Added dual-branch ASCII trees and folder directory to `README.md`. |
| **v0.1** | 2026-12-10 | `main` | Initial setup with `st/` tracking scripts and `index.py` launcher. |
