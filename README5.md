# 🐍 python-drafts
README5.md
Welcome to my personal Python learning repository! This space contains my step-by-step practice scripts, math lecture rule implementations, and everyday tracking tools as I build my programming skills.

---

## 🌳 Branch Overview & Folder Trees

This repository uses three main branches so I can experiment freely without breaking finished work:
* **[`7-11-17-12-2026` branch](https://github.com/pkm202602/python-drafts/tree/7-11-17-12-2026/)** – Active Experiments workspace for writing new scripts, testing math rules, and organizing upcoming folders.
* **[`draft` branch](https://github.com/pkm202602/python-drafts/tree/draft)** – Active workspace for writing new scripts, testing math rules, and organizing upcoming folders.
* **[`main` branch](https://github.com/pkm202602/python-drafts/tree/main/)** – Stable branch containing completed, verified, and documented folders merged from `draft`.



### 🚧 `7-11-17-12-2026` Branch Structure (Active Experiments Workspace)
<!-- 7-11-17-12-2026_TREE_START -->
```
python-drafts/ (branch: 7-11-17-12-2026)
    ├── .github/
    │   └── workflows/
    │       └── sync-readme.yml
    ├── draft/
    │   ├── index.py
    │   ├── README.md
    │   └──  stepwise-math/                # has same in https://github.com/pkm202602/python-drafts/blob/7-11-17-12-2026/miscellaneous/series1/
    │       ├── main.py                         # Master CLI launcher (single entry point)
    │       ├── README.md                       # Project documentation & usage guide
    │       └── solvers/                        # Step-by-step solver modules
    │           ├── __init__.py                 # Package initializer
    │           ├── manual_root_solver.py       # Prime factorization n-th roots & decimal square roots
    │           ├── manual_gcf_lcm.py           # Shared prime-ladder GCF & LCM solver
    │           ├── manual_long_division.py     # Digit-by-digit DMSB long division
    │           └── manual_quadratic.py         # Step-by-step Quadratic Formula solver
    ├── math_01_to_22/                  # Mathematics Lectures 01–22 (In Progress)
    │   ├── lecture_01_exponents/
    │   │   ├── index.py
    │   │   └── README.md
    │   ├── index.py
    │   └── README.md
    ├── miscellaneous/                       # contains folders and files that are to be classified
    │   ├── index.py
    │   ├── README.md
    │   ├── articles/
    │   │   ├── vienna_convention_on_dr_1961_v2.py
    │   │   └── vienna_convention_on_dr_1961.py
    │   ├── roots/
    │   │   ├── index.py
    │   │   ├── README.md
    │   │   ├── root_combined_prime_factorization_and_decimal_long_division.py
    │   │   ├── root_combined_v2_fixed.py
    │   │   ├── root_combined_v3_prime_decimal_algebra.py
    │   │   ├── root_combined_v4_prime_decimal_algebra_fractions.py
    │   │   ├── root_combined_v5_prime_decimal_algebra_fractions.py
    │   │   ├── root_decimal_long_division.py
    │   │   └── root_prime_factorization.py
    │   ├── series1/                       # contains random files that are to be classified
    │   │   ├── index_v2.py
    │   │   ├── index.py
    │   │   ├── main.py
    │   │   ├── manual_gcf_lcm.py
    │   │   ├── manual_long_division.py
    │   │   ├── manual_quadratic.py
    │   │   ├── manual_root_solver_v2.py
    │   │   ├── manual_root_solver.py
    │   │   ├── README-v2.md
    │   │   ├── README.md
    │   │   ├── urls_to_test_code_v2.py
    │   │   └── urls_to_test_code.py
    │   ├── all_markdown/                         # all the .md files will be here from yy1.md to zzz.md  (mainly displays all branch instructions)
    │   │   ├── README-v2.md                      # from folder series1 to display ...
    │   │   └── README_draft2.md                  # https://github.com/pkm202602/python-drafts/tree/7-11-17-12-2026/draft
    │   ├── all_index/                         # all the .py files will be here from yy1.md to zzz.md  (mainly displays all branch instructions)
    │   │   ├── index-v2.py                      # from folder series1 to display ...
    │   │   └── index_draft2.py
    │   └── utilities/
    │       ├── README.md
    │       ├── index.py
    │       ├── dollar-euro-pound-rate-today.py
    │       ├── live_time.py
    │       ├── phase-of-moon.py
    │       ├── read-newspaper-list-headlines-output.py
    │       └── word-search.py
    ├── st/                             # [Full Name : Subject Test] (Active)
    │   ├── README.md
    │   ├── index.py
    │   ├── st_16_tracking.py
    │   └── st_16.py
    ├── templates/
    │   ├── create_module.py
    │   ├── index_template.py
    │   └── README_template.md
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
    ├── w/                              # [Full Name : Written (final-200/100 each)] (Upcoming)
    │   └── .gitkeep
    ├── index.py
    ├── README.md
    ├── README1.md            # need to move in python-drafts/ miscellaneous/ all_markdown/ 
    └── README2.md            # need to move in python-drafts/miscellaneous/all_markdown/ 
```
<!-- 7-11-17-12-2026_TREE_END -->

### ✅ `draft` Branch Structure (Active & Verified)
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
* **`finance/`** *(Name TBD)* –  *(Upcoming)*  [**daily calculations**], Everyday scripts for `monthly_cost.py`, `debit_credit.py`, and `monthly_saving.py`.
* **`miscellaneous`**  *(Name TBD)* –  *(Upcoming)* 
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
| **v0.3.1** | 2026-12-16 | `7-11-17-12-2026` | Added `templates` structure and auto-syncing `index_template`. |
| **v0.3.0** | 2026-12-16 | `draft` | Added `math_01_to_22` structure and auto-syncing `index.py`. |
| **v0.2.0** | 2026-12-15 | `draft` | Added triple-branch ASCII trees and folder directory to `README.md`. |
| **v0.1.0** | 2026-12-10 | `main` | Initial setup with `st/` tracking scripts and `index.py` launcher. |




## ✅ Summary Checklist

Use this quick checklist to make sure README covers all the bases:

- [ ] **Dev Container option:** — Add a `devcontainer.json` and explain how to reopen in container.
- [ ] **Settings Sync caveat:** — Warn that extensions are not synced to remote windows.
- [ ] **Python environment:** — Specify how the virtual environment is created and discovered.
- [ ] **Remote-SSH option:** — Document SSH configuration and common timeout fixes.
- [ ] **Troubleshooting table:** — Include the most common remote connection pitfalls.

---
