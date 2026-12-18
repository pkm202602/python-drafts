from decimal import Decimal, getcontext
import math

# Set high precision for exact decimal string parsing
getcontext().prec = 50


# ==============================================================================
# MODE 1: PRIME FACTORIZATION METHOD (Whole Numbers & Any Root Index)
# ==============================================================================
def get_prime_division_steps(n):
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
    print("\n" + "=" * 64)
    print(f"MANUAL PRIME FACTORIZATION GUIDE: {root_index}-th root of {number}")
    print("=" * 64)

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
        print("=" * 64 + "\n")
        return

    factors, ladder_steps = get_prime_division_steps(abs_num)

    # Step 1: Prime Division Ladder
    print("\n--- STEP 1: Draw the Prime Division Ladder on Paper ---")
    print("Divide by small prime numbers (2, 3, 5, 7...) until you reach 1:\n")

    max_div_width = max(len(str(d)) for d, _ in ladder_steps)
    max_num_width = len(str(abs_num))

    for div, current_val in ladder_steps:
        print(f"  {str(div).rjust(max_div_width)} │ {current_val}")
        print(f"  {' ' * max_div_width} └─" + "─" * max_num_width)
    print(f"  {' ' * max_div_width}   1\n")

    factor_str = " × ".join(map(str, factors))
    print(f"  Write out all factors:  {abs_num} = {factor_str}")

    # Step 2: Group Identical Factors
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

    root_label = (
        "√" if root_index == 2 else "∛" if root_index == 3 else f"{root_index}√"
    )

    print(f"\n--- STEP 2: Group Identical Factors in Sets of {root_index} ---")
    print(
        f"Circle or bracket every {root_index} matching numbers inside the"
        " root:\n"
    )
    print(
        f"  {root_label}({abs_num}) = {root_label}("
        f" {' × '.join(groups_display)} )"
    )

    # Step 3: Move Complete Groups Outside
    print("\n--- STEP 3: Bring One Number Outside per Group ---")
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

    # Step 4: Final Answer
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
        print(
            f"  Simplified Radical = {sign}{outside_val}{root_label}({inside_val})"
        )
        print(f"  Decimal Approximation ≈ {decimal_est}")

    print("=" * 64 + "\n")


# ==============================================================================
# MODE 2: DECIMAL LONG-DIVISION METHOD (Square Roots of Decimals & Non-Squares)
# ==============================================================================
def explain_decimal_sqrt(num_str, decimal_places=3):
    print("\n" + "=" * 64)
    print(f"MANUAL LONG DIVISION SQUARE ROOT: √({num_str})")
    print("=" * 64)

    if not isinstance(decimal_places, int) or decimal_places < 1:
        print("Error: Decimal places must be a positive integer (1 or higher).")
        return

    try:
        val = Decimal(num_str)
    except Exception:
        print("Error: Please enter a valid number (e.g., 152.2756 or 5).")
        return

    if val < 0:
        print("Error: Cannot find the square root of a negative number.")
        return

    if val == 0:
        print("Step 1: The square root of 0 is 0.")
        print("=" * 64 + "\n")
        return

    if "." in num_str:
        int_part, frac_part = num_str.split(".")
    else:
        int_part, frac_part = num_str, ""

    int_part = int_part.lstrip("0") or "0"

    if len(int_part) % 2 != 0:
        int_part = "0" + int_part

    target_frac_len = max(len(frac_part), decimal_places * 2)
    if target_frac_len % 2 != 0:
        target_frac_len += 1
    frac_part = frac_part.ljust(target_frac_len, "0")

    int_pairs = [int_part[i : i + 2] for i in range(0, len(int_part), 2)]
    frac_pairs = [frac_part[i : i + 2] for i in range(0, len(frac_part), 2)]
    paired_display = " ".join(int_pairs) + " . " + " ".join(frac_pairs)

    print("\n--- STEP 1: Pair the Digits in Groups of 2 ---")
    print("• Move LEFT from the decimal point for whole digits.")
    print("• Move RIGHT from the decimal point for decimal digits.")
    print(f"  Paired setup:  {paired_display}")

    all_pairs = int_pairs + frac_pairs
    decimal_index = len(int_pairs)

    quotient_digits = []
    remainder = 0
    current_quotient = 0
    history_lines = []

    print("\n--- STEP 2: Solve Pair by Pair ---")

    for step, pair_str in enumerate(all_pairs):
        if step == decimal_index:
            quotient_digits.append(".")
            print(
                "\n  [!] Crossed the decimal point -> Write '.' in the top"
                " answer."
            )

        pair_val = int(pair_str)
        dividend = remainder * 100 + pair_val

        print(f"\n  Sub-step {step + 1} (Pair '{pair_str}'):")
        if step == 0:
            x = 0
            while (x + 1) * (x + 1) <= dividend:
                x += 1
            divisor = x
            product = x * x
            print(
                f"  • Largest 'x' where (x × x) ≤ {dividend}:  {x} × {x} ="
                f" {product}"
            )
        else:
            doubled = current_quotient * 2
            x = 0
            while (doubled * 10 + (x + 1)) * (x + 1) <= dividend:
                x += 1
            divisor = doubled * 10 + x
            product = divisor * x
            print(f"  • Bring down '{pair_str}' -> New dividend is {dividend}")
            print(f"  • Double top answer ({current_quotient} × 2 = {doubled})")
            print(
                f"  • Find 'x' so ({doubled}x × x) ≤ {dividend}:  {divisor} ×"
                f" {x} = {product}"
            )

        remainder = dividend - product
        current_quotient = current_quotient * 10 + x
        quotient_digits.append(str(x))

        print(f"  • Subtract: {dividend} - {product} = {remainder}")
        print(f"  • Top answer so far: {''.join(quotient_digits)}")

        history_lines.append((divisor, x, dividend, product, remainder))

        if remainder == 0 and step >= decimal_index - 1:
            remaining_pairs = all_pairs[step + 1 :]
            if all(p == "00" for p in remaining_pairs):
                print("\n  [✓] Remainder is 0 with no digits left. Exact root!")
                break

    final_ans = "".join(quotient_digits).rstrip(".")

    print("\n--- STEP 3: Copy This Layout Onto Your Paper ---")
    margin = " " * 10
    print(f"{margin}   {final_ans}")
    print(f"{margin}  ┌" + "─" * (len(paired_display) + 2))
    print(f"{margin}√ │ {paired_display}")

    for idx, (div, digit, divd, prod, rem) in enumerate(history_lines):
        left_label = f"{div}×{digit}".rjust(8)
        indent = "  " * idx
        if idx > 0:
            print(f"{margin}  │ {indent}{divd}")
        print(f"{left_label}  │ {indent}-{prod}")
        print(f"{margin}  │ {indent}────")
        if idx == len(history_lines) - 1:
            print(f"{margin}  │ {indent} {rem}")

    print("\n" + "=" * 64)
    print(f"FINAL ANSWER: √({num_str}) = {final_ans}")
    print("=" * 64 + "\n")


# ==============================================================================
# MAIN INTERACTIVE MENU
# ==============================================================================
def main():
    while True:
        print("\n" + "*" * 64)
        print("  MANUAL STEP-BY-STEP ROOT CALCULATOR (manual_root_solver.py)")
        print("*" * 64)
        print("1. Prime Factorization Method (Whole numbers, nth roots)")
        print("2. Decimal Long-Division Method (Decimals & exact digits)")
        print("3. Exit")
        print("*" * 64)

        choice = input("Choose a method (1, 2, or 3): ").strip()

        if choice == "1":
            try:
                num = int(
                    input("Enter a whole number (e.g., 72 or 216): ").strip()
                )
                idx_input = input(
                    "Enter root index (2 for square, 3 for cube, default 2): "
                ).strip()
                idx = int(idx_input) if idx_input else 2
                explain_prime_factor_root(num, idx)
            except ValueError:
                print(
                    "\n[!] Error: Please enter valid whole numbers for this"
                    " mode."
                )

        elif choice == "2":
            user_num = input(
                "Enter a decimal or whole number (e.g., 152.2756 or 5): "
            ).strip()
            places_input = input(
                "Decimal places if not exact (default 3): "
            ).strip()

            if not places_input:
                places = 3
            else:
                try:
                    places = int(places_input)
                    if places < 1:
                        print(
                            "\n[!] Error: Decimal places must be 1 or higher."
                        )
                        continue
                except ValueError:
                    print(
                        "\n[!] Error: Please enter a valid positive whole"
                        " number for decimal places."
                    )
                    continue

            explain_decimal_sqrt(user_num, places)

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("\n[!] Invalid option. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()


<!--
Here is your file: manual_root_solver_v2.py
This updated script adds strict validation in both the interactive menu and explain_decimal_sqrt() so that zero, negative, or non-integer inputs for decimal places display a clear error message instead of silently falling back to the default or running with invalid settings.
Would you like me to:
Update README.md to document the new decimal-place validation rule and include sample terminal outputsAdd an Algebraic Variable Simplifier as Option 3 in the menu
-->
<!--

-->
