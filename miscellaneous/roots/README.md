# Step-by-Step Root & Radical Calculator (`root_solver.py`)

An interactive Python CLI tool that calculates and simplifies n-th roots with paper-style diagrams and step-by-step explanations. Built with only the Python standard library (`decimal`, `math`, `re`).

## Features & Modes

1. **Whole Numbers (`n`-th Roots):** Draws a prime factorization division ladder and groups identical factors.
2. **Decimal Numbers (Square Roots):** Performs pair-by-pair long division and generates a traditional hand-written bracket layout.
3. **Algebra Variables (Monomials):** Splits coefficients from variables and divides exponents by the root index.
4. **Fraction Roots:** Reduces fractions inside the radical, splits numerator and denominator roots, and rationalizes the denominator automatically.

---

## Quick Start

Run the script from your terminal (requires Python 3.8+):

```bash
python root_solver.py
```

```text
************************************************************
 COMPLETE STEP-BY-STEP ROOT CALCULATOR (root_solver.py)
************************************************************
1. Whole Numbers (Prime Factorization Ladder)
2. Decimal Numbers (Pair-by-Pair Long Division)
3. Algebra Variables (Exponents like 72x^5y^4)
4. Fraction Roots (Like 18x^3/25y^2 with rationalization)
5. Exit
************************************************************
Choose a mode (1 - 5):
```

---

## Sample Outputs

### Mode 1: Whole Numbers (\(\sqrt{72}\))

```text
================================================================
MODE 1: PRIME FACTORIZATION (2-th root of 72)
================================================================

--- STEP 1: Draw the Prime Division Ladder on Paper ---
Divide by small prime numbers (2, 3, 5, 7...) until you reach 1:

  2 │ 72
  2 │ 36
  2 │ 18
  3 │ 9
  3 │ 3
    └───
      1

  Factors: 72 = 2 × 2 × 2 × 3 × 3

--- STEP 2: Group Identical Factors in Sets of 2 ---
  √(72) = √( (2 × 2) × 2 × (3 × 3) )

--- STEP 3: Move Complete Groups Outside ---
  = (2 × 3) × √(2)

--- STEP 4: Final Answer ---
  Simplified Radical    = 6√(2)
  Decimal Approximation ≈ 8.4853
================================================================
```

### Mode 2: Decimal Numbers (\(\sqrt{152.2756}\))

```text
================================================================
MODE 2: DECIMAL LONG-DIVISION SQUARE ROOT: √(152.2756)
================================================================

--- STEP 1: Pair Digits in Groups of 2 ---
• Move LEFT from the decimal point for whole numbers.
• Move RIGHT from the decimal point for decimals.
  Paired setup: 01 52 . 27 56

--- STEP 3: Copy This Layout Onto Your Paper ---
           12.34
          ┌───────────────
        √ │ 01 52 . 27 56
     1×1  │ -1
          │ ────
          │  52
    22×2  │  -44
          │  ────
          │   827
   243×3  │   -729
          │   ────
          │    9856
  2464×4  │    -9856
          │    ────
          │        0

================================================================
FINAL ANSWER: √(152.2756) = 12.34
================================================================
```

### Mode 3: Algebra Variables (\(\sqrt{72x^5y^4}\))

```text
================================================================
MODE 3: ALGEBRAIC VARIABLE ROOT (2-th root of 72x^5y^4)
================================================================

--- STEP 1: Split the Number and Each Variable ---
  Rewrite separately: √(72) × √(x^5) × √(y^4)

--- STEP 2: Factor the Number (72) ---
  Prime factors: 72 = 2 × 2 × 2 × 3 × 3
  Groups of 2 outside: 6 | Leftover inside: 2

--- STEP 3: Divide Variable Exponents by 2 ---
  Rule: Quotient goes OUTSIDE the root, Remainder stays INSIDE.
  • x^5: 5 ÷ 2 = 2 remainder 1
    -> Outside: x^2 | Inside: x
  • y^4: 4 ÷ 2 = 2 remainder 0
    -> Outside: y^2 | Inside: none

--- STEP 4: Write Final Simplified Expression ---
  Final Answer = 6x^2y^2√(2x)
================================================================
```

### Mode 4: Fraction Roots (\(\sqrt{\frac{18x^3}{25y^2}}\))

```text
================================================================
MODE 4: FRACTION ROOT (2-th root of 18x^3/25y^2)
================================================================

--- STEP 1: Reduce the Fraction Inside the Root ---
  Reduced inside: √( 18x^3 / 25y^2 )

--- STEP 2: Split Into Top and Bottom Roots ---
  = √(18x^3) / √(25y^2)

--- STEP 3: Simplify Top and Bottom Roots ---
  = 3x√(2x) / 5y

--- STEP 4: Rationalization Check ---
  Denominator has no root left. No rationalization needed!

--- STEP 5: Final Simplified Answer ---
  Final Answer = (3x√(2x)) / (5y)
================================================================
```

---

## Directory Overview

| File | Description |
| :--- | :--- |
| `root_solver.py` | Complete 4-mode interactive root & radical calculator (`v4`). |
| `root_prime_factorization.py` | Standalone draft for Mode 1 (whole-number prime ladder). |
| `root_decimal_long_division.py` | Standalone draft for Mode 2 (decimal long-division bracket). |
