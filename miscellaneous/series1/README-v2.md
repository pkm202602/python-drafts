<!--
Update README.md to document the complete 4-module stepwise-math project suite

Here is your file: README-v2.md
This updated documentation covers the full stepwise-math project structure, Python 3.9+ requirements, instructions for running either the master main.py launcher or standalone modules, and feature breakdowns for all four solvers (manual_root_solver.py, manual_gcf_lcm.py, manual_long_division.py, and manual_quadratic.py).
Would you like me to generate the downloadable main.py launcher wired up to all four solver modules so your project folder is complete?
  --->
# Stepwise Math (`stepwise-math`)

An interactive command-line Python study suite that teaches and solves arithmetic and algebra problems using traditional pen-and-paper methods, complete with visual ASCII ladders, brackets, and step-by-step breakdowns.

## Project Structure

```text
stepwise-math/
├── main.py                         # Master CLI launcher (single entry point)
├── README.md                       # Project documentation & usage guide
└── solvers/                        # Step-by-step solver modules
    ├── __init__.py                 # Package initializer
    ├── manual_root_solver.py       # Prime factorization n-th roots & decimal square roots
    ├── manual_gcf_lcm.py           # Shared prime-ladder GCF & LCM solver
    ├── manual_long_division.py     # Digit-by-digit DMSB long division
    └── manual_quadratic.py         # Step-by-step Quadratic Formula solver
```

## Requirements

* **Python 3.9+** (uses standard library modules `decimal`, `fractions`, and `math` including `math.prod` and `math.lcm`)
* **Zero External Dependencies**

## How to Run

### Option A: Launch the Complete Suite (`main.py`)
1. Open your terminal or command prompt and navigate to the `stepwise-math/` root folder:
   ```bash
   cd path/to/stepwise-math
   ```
2. Run the master launcher:
   ```bash
   python main.py
   ```
   *(On macOS or Linux, use `python3 main.py`.)*

### Option B: Run Any Module Standalone
Every script inside `solvers/` has its own interactive menu and can be executed directly:
```bash
python solvers/manual_root_solver.py
python solvers/manual_gcf_lcm.py
python solvers/manual_long_division.py
python solvers/manual_quadratic.py
```

---

## Included Modules

### 1. Roots & Radicals (`solvers/manual_root_solver.py`)
* **Mode 1 — Prime Factorization Method:** Builds an ASCII prime division ladder for whole numbers, groups matching prime factors according to the root index (square roots, cube roots, *n*-th roots), simplifies radicals (e.g., `√72 = 6√(2)`), and gives a 4-decimal approximation.
* **Mode 2 — Decimal Long-Division Method:** Pairs digits left and right from the decimal point and generates a traditional long-division square-root bracket for decimals and non-perfect squares (e.g., `√152.2756` or `√5`).

### 2. GCF & LCM Shared Ladder (`solvers/manual_gcf_lcm.py`)
* Accepts two or more positive integers (e.g., `24, 36, 60`).
* Draws a single shared prime division ladder:
  * Marks primes that divide **all** numbers evenly with `*` and multiplies them for the **Greatest Common Factor (GCF)**.
  * Continues dividing remaining numbers (carrying down non-multiples) until all columns reach `1`, multiplying the entire left column for the **Least Common Multiple (LCM)**.

### 3. Long Division (`solvers/manual_long_division.py`)
* Solves whole-number and decimal division (`dividend ÷ divisor`) using the **Divide – Multiply – Subtract – Bring down (DMSB)** cycle.
* Automatically shifts decimal points right in both numbers when dividing by a decimal divisor.
* Prints an aligned ASCII division bracket with each quotient digit placed directly above its column.

### 4. Quadratic Equations (`solvers/manual_quadratic.py`)
* Solves `ax² + bx + c = 0` for integer, decimal, or fractional coefficients (e.g., `1/2`).
* Walks through identifying `a, b, c`, evaluating and classifying the discriminant (`Δ = b² - 4ac`), simplifying square-root radicals (including imaginary `i` terms when `Δ < 0`), reducing common factors, and displaying decimal approximations.
