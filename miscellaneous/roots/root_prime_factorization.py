# python-draft/miscellaneous/root_files/root.py               in 7-11-17-12-2026
# python-draft/miscellaneous/standalone_prime_factorization_script_root.py               in 7-11-17-12-2026
""" 
 here repo is python-draft , miscellaneous is others like draft[here all files that is to be catagorized will be saved] ,; there will be different types of root.py ,files like standalone_prime_factorization_script_root.py is one of them, 
 and 7-11-17-12-2-26 is the repo branch ,
""" 

# Final name: python-draft/miscellaneous/roots/root_prime_factorization.py

# Welcome to Python project!
# Here is the standalone Prime Factorization Root script (root.py) upgraded with an ASCII division ladder diagram (2 | 72) so students can see the exact step-by-step prime division table they need to draw in their notebooks, followed by grouping and simplification.

# Standalone Prime Factorization Script (root.py)

import math


def get_prime_division_steps(n):
    """Returns both the list of prime factors and each division row for drawing a ladder."""
    factors = []
    ladder_steps = []
    divisor = 2
    temp = n

    while divisor * divisor <= temp:
        while temp % divisor == 0:
            ladder_steps.append((divisor, temp))
            factors.append(divisor)
            temp //= divisor
        divisor += 1

    if temp > 1:
        ladder_steps.append((temp, temp))
        factors.append(temp)

    return factors, ladder_steps


def explain_prime_factor_root(number, root_index=2):
    print("\n" + "=" * 62)
    print(f"MANUAL PRIME FACTORIZATION GUIDE: {root_index}-th root of {number}")
    print("=" * 62)

    if root_index < 2:
        print("Error: Root index must be 2 or higher.")
        return

    if number < 0 and root_index % 2 == 0:
        print(
            "Error: Cannot find an even root of a negative number in real"
            " numbers."
        )
        return

    is_negative = number < 0
    abs_num = abs(number)

    if abs_num == 0 or abs_num == 1:
        print(
            f"\nStep 1: The {root_index}-th root of {number} is simply"
            f" {number}."
        )
        print("=" * 62 + "\n")
        return

    factors, ladder_steps = get_prime_division_steps(abs_num)

    # --- STEP 1: Draw the Prime Division Ladder ---
    print("\n--- STEP 1: Draw the Prime Division Ladder on Paper ---")
    print("Divide by the smallest prime number (2, 3, 5, 7...) until you reach 1:\n")

    max_div_width = max(len(str(d)) for d, _ in ladder_steps)
    max_num_width = len(str(abs_num))

    for div, current_val in ladder_steps:
        print(f"  {str(div).rjust(max_div_width)} │ {current_val}")
        print(f"  {' ' * max_div_width} └─" + "─" * max_num_width)
    print(f"  {' ' * max_div_width}   1\n")

    factor_str = " × ".join(map(str, factors))
    print(f"  Write out all factors:  {abs_num} = {factor_str}")

    # --- STEP 2: Group Identical Numbers ---
    counts = {}
    for f in factors:
        counts[f] = counts.get(f, 0) + 1

    outside_numbers = []
    inside_numbers = []
    groups_display = []

    for prime, count in counts.items():
        full_groups = count // root_index
        remainder = count % root_index

        for _ in range(full_groups):
            outside_numbers.append(prime)
            group_text = "(" + " × ".join([str(prime)] * root_index) + ")"
            groups_display.append(group_text)

        for _ in range(remainder):
            inside_numbers.append(prime)
            groups_display.append(str(prime))

    root_label = "√" if root_index == 2 else f"∛" if root_index == 3 else f"{root_index}√"

    print(f"\n--- STEP 2: Group Identical Factors in Sets of {root_index} ---")
    print(f"Circle or bracket every {root_index} matching numbers inside the root:\n")
    print(f"  {root_label}({abs_num}) = {root_label}( {' × '.join(groups_display)} )")

    # --- STEP 3: Move Complete Groups Outside ---
    print(f"\n--- STEP 3: Bring One Number Outside per Group ---")
    print(
        f"Each group of {root_index} comes out as a single number in front:\n"
    )

    outside_val = math.prod(outside_numbers) if outside_numbers else 1
    inside_val = math.prod(inside_numbers) if inside_numbers else 1

    if outside_numbers:
        out_str = " × ".join(map(str, outside_numbers))
        if inside_numbers:
            in_str = " × ".join(map(str, inside_numbers))
            print(f"  = ({out_str}) × {root_label}({in_str})")
        else:
            print(f"  = {out_str}")
    else:
        print(
            f"  No groups of {root_index} found. Nothing can be moved outside."
        )

    # --- STEP 4: Final Answer ---
    print("\n--- STEP 4: Multiply to Write Final Answer ---")
    sign = "-" if is_negative else ""

    if inside_val == 1:
        print(f"  Exact Answer = {sign}{outside_val}")
    elif outside_val == 1:
        decimal_est = round(
            (-1 if is_negative else 1) * (abs_num ** (1 / root_index)), 4
        )
        print(
            f"  Simplified Radical = {sign}{root_label}({inside_val}) (cannot be"
            " simplified further)"
        )
        print(f"  Decimal Approximation ≈ {decimal_est}")
    else:
        decimal_est = round(
            (-1 if is_negative else 1) * (abs_num ** (1 / root_index)), 4
        )
        print(f"  Simplified Radical = {sign}{outside_val}{root_label}({inside_val})")
        print(f"  Decimal Approximation ≈ {decimal_est}")

    print("=" * 62 + "\n")


if __name__ == "__main__":
    try:
        num = int(input("Enter a whole number (e.g., 72 or 216): ").strip())
        idx_input = input("Enter root index (2 for square, 3 for cube, default 2): ").strip()
        idx = int(idx_input) if idx_input else 2
        explain_prime_factor_root(num, idx)
    except ValueError:
        print("Error: Please enter valid whole numbers.")

