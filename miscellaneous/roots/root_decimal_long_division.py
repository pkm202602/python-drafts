# python-drafts/blob/7-11-17-12-2026/miscellaneous/roots/root_prime_factorization.py 
# root_decimal_long_division.py

# Final name: python-draft/miscellaneous/roots/root_prime_factorization.py

"""
Here is the standalone Decimal Long-Division Square Root script (root.py) upgraded with an ASCII long-division bracket visual so you can see both the step-by-step rules and the exact layout to draw on paper.

Standalone Decimal Long-Division Script (root.py)
"""

from decimal import Decimal, getcontext

# Set high precision for exact decimal string parsing
getcontext().prec = 50


def explain_decimal_sqrt(num_str, decimal_places=3):
    print("\n" + "=" * 64)
    print(f"MANUAL LONG DIVISION SQUARE ROOT: √({num_str})")
    print("=" * 64)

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
        return

    # Separate whole number and decimal parts
    if "." in num_str:
        int_part, frac_part = num_str.split(".")
    else:
        int_part, frac_part = num_str, ""

    # Clean leading zeros on whole number part
    int_part = int_part.lstrip("0") or "0"

    # Pad whole number on the LEFT so it has an even number of digits
    if len(int_part) % 2 != 0:
        int_part = "0" + int_part

    # Pad decimal part on the RIGHT to cover desired decimal places
    target_frac_len = max(len(frac_part), decimal_places * 2)
    if target_frac_len % 2 != 0:
        target_frac_len += 1
    frac_part = frac_part.ljust(target_frac_len, "0")

    # Split into pairs of 2 digits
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
    history_lines = []  # Stores rows for the final hardcopy bracket diagram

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

        # Stop early if exact root is found and no original digits remain
        if remainder == 0 and step >= decimal_index - 1:
            remaining_pairs = all_pairs[step + 1 :]
            if all(p == "00" for p in remaining_pairs):
                print("\n  [✓] Remainder is 0 with no digits left. Exact root!")
                break

    final_ans = "".join(quotient_digits).rstrip(".")

    # --- STEP 3: Hardcopy Layout Diagram ---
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


if __name__ == "__main__":
    user_num = input("Enter a decimal or whole number (e.g., 152.2756 or 5): ").strip()
    places_input = input("Decimal places if not exact (default 3): ").strip()
    places = int(places_input) if places_input.isdigit() else 3
    explain_decimal_sqrt(user_num, places)

