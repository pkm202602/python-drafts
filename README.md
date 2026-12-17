# 🐍 python-drafts

A personal workspace for learning Python through modular math rules, exam tracking tools, and daily utility scripts.

## 🌳 Branch Strategy & Full Repo Structure

This repository is split into two primary branches:
- **`draft`** — Active development branch for writing new scripts and organizing upcoming modules.
- **`main`** — Release branch holding tested, completed folders merged from `draft`.

The combined repository layout across both branches is synced automatically below:

<!-- REPO_TREE_START -->
```text
python-drafts/  [main & draft]
├── README.md        [main, draft]
├── index.py         [main, draft]
├── st/              [main, draft]
├── math_01_to_22/   [draft]
└── finance/         [draft]
```
<!-- REPO_TREE_END -->

## 📁 Folder Guide

- **`st/`** *(Active)* — Subject Test menu launcher and progress trackers.
- **`math_01_to_22/`** *(In Progress)* — Python implementations of mathematical rules across 22 lectures (exponents, logarithms, series, and formulas).
- **Upcoming Exam Modules** — Dedicated folders (`sft/`, `mt/`, `mt_w/`, `ev/`, `at/`, `ct/`, `w/`) for final, model, monthly, evaluation, assignment, class, and written tests.
- **`finance/`** *(Upcoming)* — Daily personal finance calculators for monthly expenses, savings, and debit/credit tracking.

## 📐 Math Curriculum Progress

- [ ] **Lectures 01–03:** Exponents, Logarithms, and Arithmetic/Geometric Series
- [ ] **Lectures 04–06:** Core Mathematical Formulas (Parts 1–3)
- [ ] **Lectures 07–22:** Upcoming modules

## 🚀 Quick Start

Run the root menu script from your terminal to view the live multi-branch tree and launch any folder:

```bash
python index.py
```

## 🛠 Conventions

- **Snake Case:** Every directory and script uses `lowercase_snake_case` for clean imports.
- **In-Place Edits:** Scripts are updated directly and versioned via Git commits rather than duplicate `_v2` files.
- **Automated Docs:** Pushing changes to `main` or `draft` triggers GitHub Actions to refresh the repository tree above.
