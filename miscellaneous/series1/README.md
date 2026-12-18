# Manual Step-by-Step Root Calculator (`manual_root_solver.py`)

An interactive command-line Python utility that teaches and solves square roots and *n*-th roots using traditional pen-and-paper methods, complete with visual ASCII diagrams you can copy directly onto paper.

## Features

* **Mode 1 — Prime Factorization Method:** Breaks whole numbers down using a prime division ladder, groups identical factors based on the root index (square root, cube root, *n*-th root), simplifies radicals, and provides decimal approximations.
* **Mode 2 — Decimal Long-Division Method:** Computes exact or high-precision square roots for decimals and non-square numbers by pairing digits and generating a traditional long-division bracket layout.
* **Zero External Dependencies:** Built strictly with Python's standard library (`decimal` and `math`).
* **Interactive Looping Menu:** Solve multiple problems in a single session without restarting the script.

## Requirements

* **Python 3.8+** (uses `math.prod`)

## How to Run

1. Open your terminal or command prompt.
2. Navigate to the directory containing `manual_root_solver.py`:
   ```bash
   cd path/to/your/folder
   ```
3. Run the script:
   ```bash
   python manual_root_solver.py
   ```
   *(On macOS or Linux, you may need to use `python3 manual_root_solver.py`.)*

## Usage Guide

When launched, the program displays an interactive menu:

```text
****************************************************************
  MANUAL STEP-BY-STEP ROOT CALCULATOR (manual_root_solver.py)
****************************************************************
1. Prime Factorization Method (Whole numbers, nth roots)
2. Decimal Long-Division Method (Decimals & exact digits)
3. Exit
****************************************************************
Choose a method (1, 2, or 3):
```

### Option 1: Prime Factorization Method
Best when you need **exact simplified radicals** (such as `6√(2)`) or **higher-order roots** (such as cube roots `∛(216)`).

1. Enter `1` at the main menu.
2. Enter a whole number (positive or negative for odd roots, e.g., `72` or `-27`).
3. Enter the root index (`2` for square root, `3` for cube root, etc., or press `Enter` for the default `2`).
4. Follow the generated 4-step breakdown:
   * **Step 1:** Prime division ladder and full prime factorization.
   * **Step 2:** Grouping matching prime factors into sets matching the root index.
   * **Step 3:** Moving complete groups outside the radical.
   * **Step 4:** Final simplified radical and 4-decimal approximation.

### Option 2: Decimal Long-Division Method
Best when working with **decimal numbers** (such as `152.2756`) or finding **exact decimal digits** of non-perfect squares (such as `5`) by hand.

1. Enter `2` at the main menu.
2. Enter a positive whole or decimal number (e.g., `152.2756` or `5`).
3. Enter the desired number of decimal places if the root is irrational (or press `Enter` for the default `3`).
4. Follow the generated 3-step breakdown:
   * **Step 1:** Digit pairing left and right from the decimal point.
   * **Step 2:** Pair-by-pair divisor doubling, trial digit selection, and subtraction.
   * **Step 3:** Complete ASCII long-division bracket formatted for copying onto paper.

### Option 3: Exit
Enter `3` at the main menu to close the program.







<!-- This documentation file covers the requirements, terminal execution instructions, and step-by-step walkthroughs for both the Prime Factorization Method and the Decimal Long-Division Method in manual_root_solver.py.
Would you like me to:
Add sample terminal outputs (such as √72 and √152.2756) directly into the README.mdAdd input validation to manual_root_solver.py for negative or zero decimal places in Mode 2 -->
