
"""

Build the manual_long_division.py module next

Here is your file: manual_long_division.py
This module implements pen-and-paper Long Division using the Divide – Multiply – Subtract – Bring down (DMSB) cycle. It automatically shifts decimal points right when dividing by a decimal divisor, walks through each digit step-by-step, and prints an aligned ASCII long-division bracket with quotient digits positioned directly above their corresponding columns.
Would you like me to:
Generate the master main.py launcher wiring together manual_root_solver, manual_gcf_lcm, and manual_long_divisionBuild the manual_quadratic.py module next

"""
from decimal import Decimal, InvalidOperation


# ==============================================================================
# HELPER: NORMALIZE DECIMALS TO INTEGER DIVIDEND & DIVISOR
# ==============================================================================
def normalize_division_inputs(dividend_str, divisor_str):
    """
    Shifts the decimal point right in both dividend and divisor until the
    divisor is a whole integer, matching the standard pen-and-paper rule.
    Returns (scaled_dividend_str, int_divisor, shift_count).
    """
    divd_dec = Decimal(dividend_str)
    divs_dec = Decimal(divisor_str)

    if divs_dec == 0:
        raise ZeroDivisionError("Cannot divide by zero.")

    # Determine how many places to shift right so divisor becomes an integer
    divs_norm = divs_dec.normalize()
    exponent = divs_norm.as_tuple().exponent
    shift = -exponent if exponent < 0 else 0

    scaled_divd = divd_dec * (Decimal(10) ** shift)
    scaled_divs = int(divs_dec * (Decimal(10) ** shift))

    # Convert scaled_divd cleanly without scientific notation
    scaled_divd_str = format(scaled_divd.normalize(), "f")
    if scaled_divd_str == "-0":
        scaled_divd_str = "0"

    return scaled_divd_str, scaled_divs, shift


# ==============================================================================
# MAIN WALKTHROUGH: MANUAL LONG DIVISION (DMSB METHOD)
# ==============================================================================
def explain_long_division(dividend_str, divisor_str, decimal_places=4):
    print("\n" + "=" * 64)
    print(f"MANUAL LONG DIVISION GUIDE: {dividend_str} ÷ {divisor_str}")
    print("=" * 64)

    if not isinstance(decimal_places, int) or decimal_places < 0:
        print("Error: Decimal places must be 0 or a positive integer.")
        return

    try:
        orig_divd = Decimal(dividend_str)
        orig_divs = Decimal(divisor_str)
    except InvalidOperation:
        print("Error: Please enter valid numbers (e.g., 125.4 or 7).")
        return

    if orig_divs == 0:
        print("Error: Division by zero is undefined.")
        return

    # Track sign separately so the bracket uses clean positive digits
    is_negative = (orig_divd < 0) ^ (orig_divs < 0)
    abs_divd_str = format(abs(orig_divd), "f")
    abs_divs_str = format(abs(orig_divs), "f")

    if abs(orig_divd) == 0:
        print("\nStep 1: 0 divided by any non-zero number is simply 0.")
        print("=" * 64 + "\n")
        return

    scaled_divd_str, divisor_int, shift = normalize_division_inputs(
        abs_divd_str, abs_divs_str
    )

    step_num = 1

    # Optional Step: Clearing Decimal in the Divisor
    if shift > 0:
        print(f"\n--- STEP {step_num}: Clear the Decimal in the Divisor ---")
        print(
            f"• Move the decimal point {shift} place(s) RIGHT in BOTH numbers"
            " so the outside divisor is a whole number:"
        )
        print(f"    {abs_divd_str} ÷ {abs_divs_str}  --->  {scaled_divd_str} ÷ {divisor_int}")
        step_num += 1

    # Split scaled dividend into integer and fractional digits
    if "." in scaled_divd_str:
        int_part, frac_part = scaled_divd_str.split(".")
    else:
        int_part, frac_part = scaled_divd_str, ""

    int_part = int_part.lstrip("0") or "0"
    frac_part = frac_part.rstrip("0")

    # Pad fractional digits with trailing zeros up to requested decimal_places
    target_frac_len = max(len(frac_part), decimal_places)
    padded_frac = frac_part.ljust(target_frac_len, "0")

    all_digits = list(int_part + padded_frac)
    decimal_pos = len(int_part)

    # Display string inside the bracket (show decimal point if fractional digits exist)
    if target_frac_len > 0:
        bracket_dividend = f"{int_part}.{padded_frac}"
    else:
        bracket_dividend = int_part

    print(f"\n--- STEP {step_num}: Divide Digit-by-Digit (D - M - S - B) ---")
    print("Follow the 4-step cycle for each digit:")
    print("  1. Divide   -> How many times does the divisor fit?")
    print("  2. Multiply -> Multiply that top digit by the divisor.")
    print("  3. Subtract -> Subtract to find what is left over.")
    print("  4. Bring down -> Drop the next digit down.\n")

    quotient_chars = []
    current_val = 0
    started_nonzero = False
    history = []  # Stores (col_end_idx, working_val, q_digit, product, rem)

    for idx, digit_char in enumerate(all_digits):
        if idx == decimal_pos:
            if not quotient_chars:
                quotient_chars.append("0")
            quotient_chars.append(".")
            print(
                "  [!] Reached decimal point -> Place '.' directly above in"
                " the quotient.\n"
            )

        digit_val = int(digit_char)
        working_val = current_val * 10 + digit_val
        q_digit = working_val // divisor_int
        product = q_digit * divisor_int
        rem = working_val - product

        # Map digit index to its visual column inside bracket_dividend
        visual_col = idx if idx < decimal_pos else idx + 1

        if q_digit > 0 or started_nonzero or idx >= decimal_pos - 1:
            started_nonzero = True
            quotient_chars.append(str(q_digit))

            print(
                f"  • Digit '{digit_char}' (working number = {working_val}):"
            )
            print(
                f"      Divide & Multiply: {divisor_int} × {q_digit} = {product}"
            )
            print(
                f"      Subtract:          {working_val} - {product} = {rem}"
            )

            history.append((visual_col, working_val, q_digit, product, rem))
        else:
            # Leading zero before decimal point (skip writing leading zeros)
            print(
                f"  • Digit '{digit_char}': {divisor_int} does not fit into"
                f" {working_val} (carry {working_val} to next digit)"
            )

        current_val = rem

        # Stop early if remainder is 0 and we have passed the decimal point & original digits
        if (
            rem == 0
            and idx >= decimal_pos - 1
            and idx >= len(int_part) + len(frac_part) - 1
        ):
            print("\n  [✓] Remainder is 0 with no digits left. Exact division!")
            break

    # Clean up trailing decimal point if decimal_places == 0
    raw_quotient = "".join(quotient_chars).rstrip(".")
    sign_prefix = "-" if is_negative and raw_quotient != "0" else ""
    final_quotient = f"{sign_prefix}{raw_quotient}"

    step_num += 1
    print(f"\n--- STEP {step_num}: Copy This Layout Onto Your Paper ---")

    # Build aligned top quotient line cleanly
    q_only = [c for c in raw_quotient if c != "."]
    aligned_top = " " * len(bracket_dividend)
    if history:
        top_chars = [" "] * (len(bracket_dividend) + 1)
        q_idx = 0
        for v_col, _, _, _, _ in history:
            if "." in raw_quotient and v_col == decimal_pos + 1:
                top_chars[decimal_pos] = "."
            top_chars[v_col] = q_only[q_idx]
            q_idx += 1
        aligned_top = "".join(top_chars).rstrip()

    div_label = str(divisor_int)
    left_pad = " " * (len(div_label) + 2)

    print(f"{left_pad}  {aligned_top}")
    print(f"{left_pad} ┌" + "─" * (len(bracket_dividend) + 2))
    print(f"{div_label} │ {bracket_dividend}")

    for h_idx, (v_col, w_val, q_dig, prod, rem) in enumerate(history):
        w_str = str(w_val)
        p_str = f"-{prod}"
        line_len = max(len(w_str), len(p_str))

        # Right-align numbers to v_col inside the bracket
        w_pos = max(0, v_col - len(w_str) + 1)
        p_pos = max(0, v_col - len(p_str) + 1)
        bar_pos = max(0, v_col - line_len + 1)

        if h_idx > 0:
            print(f"{left_pad} │ {' ' * w_pos}{w_str}")
        print(f"{left_pad} │ {' ' * p_pos}{p_str}")
        print(f"{left_pad} │ {' ' * bar_pos}{'─' * line_len}")

        if h_idx == len(history) - 1:
            r_str = str(rem)
            r_pos = max(0, v_col - len(r_str) + 1)
            print(f"{left_pad} │ {' ' * r_pos}{r_str}")

    print("\n" + "=" * 64)
    if current_val == 0:
        print(f"FINAL ANSWER: {dividend_str} ÷ {divisor_str} = {final_quotient}")
    else:
        print(
            f"FINAL ANSWER: {dividend_str} ÷ {divisor_str} ≈ {final_quotient}"
            f"  (Remainder: {current_val})"
        )
    print("=" * 64 + "\n")


# ==============================================================================
# INTERACTIVE MENU
# ==============================================================================
def main():
    while True:
        print("\n" + "*" * 64)
        print("  MANUAL STEP-BY-STEP LONG DIVISION (manual_long_division.py)")
        print("*" * 64)
        print("1. Solve a Long Division Problem (Whole numbers or Decimals)")
        print("2. Exit")
        print("*" * 64)

        choice = input("Choose an option (1 or 2): ").strip()

        if choice == "1":
            divd_input = input(
                "Enter the dividend (number being divided, e.g., 156 or 45.6): "
            ).strip()
            divs_input = input(
                "Enter the divisor (number dividing by, e.g., 12 or 0.4): "
            ).strip()
            places_input = input(
                "Max decimal places if not exact (default 4): "
            ).strip()

            if not places_input:
                places = 4
            else:
                try:
                    places = int(places_input)
                    if places < 0:
                        print(
                            "\n[!] Error: Decimal places cannot be negative."
                        )
                        continue
                except ValueError:
                    print(
                        "\n[!] Error: Please enter a valid non-negative"
                        " whole number for decimal places."
                    )
                    continue

            explain_long_division(divd_input, divs_input, places)

        elif choice == "2":
            print("Returning / Exiting Long Division Calculator!")
            break

        else:
            print("\n[!] Invalid option. Please enter 1 or 2.")


if __name__ == "__main__":
    main()


"""

Build the manual_quadratic.py module next

Here is your file: manual_quadratic.py
This module solves any quadratic equation ax² + bx + c = 0 (accepting integers, decimals, or fractions like 1/2) using the Quadratic Formula. It walks through identifying coefficients, computing and classifying the discriminant (Δ > 0, Δ = 0, or Δ < 0), simplifying square root radicals into exact form (including imaginary i terms when Δ < 0), reducing common factors, and printing decimal approximations.
Would you like me to:
Generate the master main.py launcher wiring together all four solvers (manual_root_solver, manual_gcf_lcm, manual_long_division, and manual_quadratic)Update README.md to document the complete 4-module stepwise-math project suite

"""
