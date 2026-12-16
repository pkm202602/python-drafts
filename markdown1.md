# File_name: markdown1.md
# Finite Series (সসীম ধারা)

This repository documents the definitions, formulas, and comparisons for finite mathematical series, structured for Python implementation and reference.

## Contents
* [Arithmetic Series](arithmetic_series/formulas.md)
* [Geometric Series](geometric_series/formulas.md)
* [Special Series](special_series/natural_numbers.md)

## Quick Comparison

| Feature | Arithmetic Series (সমান্তর ধারা) | Geometric Series (গুণোত্তর ধারা) |
| :---    | :---                           | :---                          |
| **Relation** | Constant **difference** between consecutive terms | Constant **ratio** between consecutive terms |
| **Constant** | Common difference ($d$) | Common ratio ($r$) |
| **General Form** | $a + (a+d) + (a+2d) + \dots$ | $a + ar + ar^2 + \dots$ |

# Arithmetic Series (সমান্তর ধারা) - Definition

An **Arithmetic Series** is a sequence of numbers in which the difference between any two consecutive terms is always constant.

* **Example:** $2 + 5 + 8 + 11 + \dots$
* **Common Difference ($d$):** $5 - 2 = 3$

# Arithmetic Series Formulas

**Variables:**
* $a$ = First term (প্রথম পদ)
* $d$ = Common difference (সাধারণ অন্তর = $\text{2nd term} - \text{1st term}$)
* $n$ = Number of terms (পদসংখ্যা)
* $l$ = Last term (শেষ পদ)

## Core Formulas

* **$n$-th Term:**
  $$T_n = a + (n - 1)d$$

* **Number of Terms ($n$):**
  $$n = \frac{l - a}{d} + 1$$

* **Sum of $n$ Terms ($S_n$):**
  $$S_n = \frac{n}{2}\{2a + (n - 1)d\}$$

* **Sum when First and Last Terms are Known:**
  $$S_n = \frac{a + l}{2} \times n$$


# Geometric Series (গুণোত্তর ধারা) - Definition

A **Geometric Series** is a sequence of numbers where the ratio between any term and its preceding term is always constant.

* **Example:** $2 + 4 + 8 + 16 + \dots$
* **Common Ratio ($r$):** $4 \div 2 = 2$


# Geometric Series Formulas

**Variables:**
* $a$ = First term (প্রথম পদ)
* $r$ = Common ratio (সাধারণ অনুপাত = $\text{2nd term} \div \text{1st term}$)
* $n$ = Number of terms (পদসংখ্যা)

## Core Formulas

* **$n$-th Term:**
  $$T_n = ar^{n-1}$$

* **Sum of $n$ Terms ($S_n$) when $r > 1$:**
  $$S_n = \frac{a(r^n - 1)}{r - 1}$$

* **Sum of $n$ Terms ($S_n$) when $r < 1$:**
  $$S_n = \frac{a(1 - r^n)}{1 - r}$$



# Special Series Formulas (First $n$ Natural Numbers)

* **Sum of First $n$ Natural Numbers ($1 + 2 + 3 + \dots + n$):**
  $$S_n = \frac{n(n + 1)}{2}$$

* **Sum of Squares ($1^2 + 2^2 + 3^2 + \dots + n^2$):**
  $$S_n = \frac{n(n + 1)(2n + 1)}{6}$$

* **Sum of Cubes ($1^3 + 2^3 + 3^3 + \dots + n^3$):**
  $$S_n = \left\{\frac{n(n + 1)}{2}\right\}^2$$

```text

│   └── lecture_03_series/
│   │     ├── README.md                 <-- Note both English & Bangla names here
│   │     ├── index.py                  <-- Optional menu for this lecture
│   │     ├── arithmetic_series/        <-- Samantor Dhara (সমান্তর ধারা)
│   │     │   ├── rule_01.py
│   │     │   ├── ...
│   │     │   ├── rule_07.py
│   │     │   └── arithmetic_series.py  <-- Combines all 7 rules
│   │     ├── geometric_series/         <-- Gunottor Dhara (গুণোত্তর ধারা)
│   │     │   ├── rule_01.py
│   │     │   ├── rule_02.py
│   │     │   ├── rule_03.py
│   │     │   └── geometric_series.py   <-- Combines all 3 rules
│   │     └── series.py                 <-- Optional master script combining both series

```
