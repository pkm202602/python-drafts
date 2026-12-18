
"""

Build the manual_quadratic.py module next

Here is your file: manual_quadratic.py
This module solves any quadratic equation ax² + bx + c = 0 (accepting integers, decimals, or fractions like 1/2) using the Quadratic Formula. It walks through identifying coefficients, computing and classifying the discriminant (Δ > 0, Δ = 0, or Δ < 0), simplifying square root radicals into exact form (including imaginary i terms when Δ < 0), reducing common factors, and printing decimal approximations.
Would you like me to:
Generate the master main.py launcher wiring together all four solvers (manual_root_solver, manual_gcf_lcm, manual_long_division, and manual_quadratic)Update README.md to document the complete 4-module stepwise-math project suite

"""
import math


# ==============================================================================
# HELPER: SHARED PRIME DIVISION LADDER FOR 2+ NUMBERS
# ==============================================================================
def get_shared_ladder_steps(numbers):
    """
    Performs the classic pen-and-paper shared division ladder.
    1. First divides by primes that divide ALL numbers evenly (GCF factors).
    2. Then continues dividing by primes that divide ANY remaining number > 1,
       carrying down numbers that aren't divisible, until all reach 1 (LCM factors).
    """
    current_row = list(numbers)
    steps = []
    divisor = 2

    while any(n > 1 for n in current_row):
        # First check if divisor divides ALL numbers (guaranteed GCF step)
        if all(n % divisor == 0 for n in current_row):
            next_row = [n // divisor for n in current_row]
            steps.append((divisor, list(current_row), True))
            current_row = next_row
        # Next check if all common divisors are exhausted; if so, divide ANY number > 1
        elif not any(
            all(n % d == 0 for n in current_row)
            for d in range(2, min(current_row) + 1)
        ):
            if any(n > 1 and n % divisor == 0 for n in current_row):
                next_row = [
                    (n // divisor if n % divisor == 0 else n)
                    for n in current_row
                ]
                steps.append((divisor, list(current_row), False))
                current_row = next_row
            else:
                divisor += 1
        else:
            divisor += 1

    return steps, current_row


# ==============================================================================
# MAIN WALKTHROUGH: MANUAL GCF & LCM CALCULATOR
# ==============================================================================
def explain_gcf_lcm(numbers):
    nums_display = ", ".join(map(str, numbers))
    print("\n" + "=" * 64)
    print(f"MANUAL GCF & LCM LADDER GUIDE: ({nums_display})")
    print("=" * 64)

    if len(numbers) < 2:
        print("Error: Please enter at least 2 whole numbers.")
        return

    if any(n < 1 for n in numbers):
        print("Error: All numbers must be positive integers (1 or higher).")
        return

    steps, final_row = get_shared_ladder_steps(numbers)

    # Calculate column widths so the ASCII ladder aligns cleanly
    all_rows = [row for _, row, _ in steps] + [final_row]
    col_widths = [
        max(len(str(row[col])) for row in all_rows)
        for col in range(len(numbers))
    ]
    max_div_width = max([len(str(d)) for d, _, _ in steps] + [1])

    def format_row(row):
        return "   ".join(
            str(val).rjust(col_widths[i]) for i, val in enumerate(row)
        )

    row_text_width = len(format_row(final_row))

    # Step 1: Draw the Shared Division Ladder
    print("\n--- STEP 1: Draw the Shared Division Ladder on Paper ---")
    print("• First, divide by primes that go into ALL numbers evenly (*).")
    print("• Once no prime divides all of them, divide ANY number you can")
    print("  and bring down the others unchanged until every column hits 1:\n")

    if not steps:
        print(f"  {' ' * max_div_width}   {format_row(final_row)}")
        print("  (All numbers are already 1!)")
    else:
        for div, row, divides_all in steps:
            marker = "*" if divides_all else " "
            tag = "  <-- divides ALL" if divides_all else "  <-- carry down non-multiples"
            print(
                f"  {str(div).rjust(max_div_width)}{marker}│ {format_row(row)}{tag}"
            )
            print(
                f"  {' ' * max_div_width} └─" + "─" * (row_text_width + 2)
            )
        print(f"  {' ' * max_div_width}   {format_row(final_row)}\n")

    # Separate factors
    common_factors = [div for div, _, divides_all in steps if divides_all]
    all_factors = [div for div, _, _ in steps]

    # Step 2: Calculate GCF (HCF)
    print("--- STEP 2: Find the GCF (Greatest Common Factor) ---")
    print("Multiply ONLY the left-side primes marked with (*) that divided ALL numbers:\n")

    if common_factors:
        gcf_val = math.prod(common_factors)
        gcf_expr = " × ".join(map(str, common_factors))
        print(f"  GCF({nums_display}) = {gcf_expr} = {gcf_val}\n")
    else:
        gcf_val = 1
        print("  No prime divided all numbers evenly.")
        print(f"  GCF({nums_display}) = 1  (Numbers are coprime)\n")

    # Step 3: Calculate LCM
    print("--- STEP 3: Find the LCM (Least Common Multiple) ---")
    print("Multiply EVERY prime down the entire left side of the ladder:\n")

    if all_factors:
        lcm_val = math.prod(all_factors)
        lcm_expr = " × ".join(map(str, all_factors))
        print(f"  LCM({nums_display}) = {lcm_expr} = {lcm_val}")
    else:
        lcm_val = 1
        print(f"  LCM({nums_display}) = 1")

    # Step 4: Summary Box
    print("\n" + "=" * 64)
    print(f"FINAL ANSWERS FOR ({nums_display}):")
    print(f"  • GCF (Greatest Common Factor) = {gcf_val}")
    print(f"  • LCM (Least Common Multiple)  = {lcm_val}")
    print("=" * 64 + "\n")


# ==============================================================================
# INTERACTIVE MENU
# ==============================================================================
def main():
    while True:
        print("\n" + "*" * 64)
        print("   MANUAL STEP-BY-STEP GCF & LCM CALCULATOR (manual_gcf_lcm.py)")
        print("*" * 64)
        print("1. Find GCF & LCM using the Shared Prime Ladder")
        print("2. Exit")
        print("*" * 64)

        choice = input("Choose an option (1 or 2): ").strip()

        if choice == "1":
            raw_input = input(
                "Enter 2 or more positive whole numbers separated by spaces or"
                " commas\n(e.g., 24 36 60 or 12, 18): "
            ).strip()

            cleaned = raw_input.replace(",", " ").split()
            if len(cleaned) < 2:
                print("\n[!] Error: Please enter at least 2 whole numbers.")
                continue

            try:
                nums = [int(item) for item in cleaned]
                if any(n < 1 for n in nums):
                    print(
                        "\n[!] Error: All numbers must be positive integers"
                        " (1 or higher)."
                    )
                    continue
                explain_gcf_lcm(nums)
            except ValueError:
                print(
                    "\n[!] Error: Please enter valid positive whole numbers"
                    " only."
                )

        elif choice == "2":
            print("Returning / Exiting GCF & LCM Calculator!")
            break

        else:
            print("\n[!] Invalid option. Please enter 1 or 2.")


if __name__ == "__main__":
    main()

"""

Update README.md to document the complete 4-module stepwise-math project suite

Here is your file: README-v2 md
This updated documentation covers the full stepwise-math project structure, Python 3.9+ requirements, instructions for running either the master main.py launcher or standalone modules, and feature breakdowns for all four solvers (manual_root_solver.py, manual_gcf_lcm.py, manual_long_division.py, and manual_quadratic.py).
Would you like me to generate the downloadable main.py launcher wired up to all four solver modules so your project folder is complete?

"""
