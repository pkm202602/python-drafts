# 📐 Lecture 01 — Exponents (`lecture_01_exponents/`)

**Status:** Active  
**Branch:** `draft`

## 📝 Overview
Python implementations and step-by-step calculators for the six fundamental laws of exponents (`lecture_01_exponents/rule_01.py` – `rule_06.py`).

## 🌳 Folder Structure
```text
math_01_to_22/
├── index.py                  # Opens any lecture_XX folder
├── README.md                 # Overview of all 22 lectures
└── lecture_01_exponents/     # [Full Name : lecture_01_exponents] 
    ├── index.py              # Drop-in menu launcher for Lecture 01
    ├── README.md             # Quick list of the 6 exponent formulas
    ├── rule_01.py            # Rule 1 implementation
    ├── rule_02.py            # Rule 2 implementation
    ├── rule_03.py            # Rule 3 implementation
    ├── rule_04.py            # Rule 4 implementation
    ├── rule_05.py            # Rule 5 implementation
    ├── rule_06.py            # Rule 6 implementation
    └── exponents.py          # Combined script importing/running all 6 rules
```

## 🧮 Exponent Rules Covered
- **`rule_01.py`** — **Product Rule:** $a^m \times a^n = a^{m+n}$
- **`rule_02.py`** — **Quotient Rule:** $\frac{a^m}{a^n} = a^{m-n}$ *(where $a \neq 0$)*
- **`rule_03.py`** — **Power of a Power:** $(a^m)^n = a^{m \times n}$
- **`rule_04.py`** — **Power of a Product / Quotient:** $(ab)^n = a^n b^n$ and $\left(\frac{a}{b}\right)^n = \frac{a^n}{b^n}$
- **`rule_05.py`** — **Zero Exponent Rule:** $a^0 = 1$ *(where $a \neq 0$)*
- **`rule_06.py`** — **Negative Exponent Rule:** $a^{-n} = \frac{1}{a^n}$ *(where $a \neq 0$)*
- **`exponents.py`** — Combined runner executing all six exponent rules together.

## 🚀 How to Run
```bash
python index.py
```
