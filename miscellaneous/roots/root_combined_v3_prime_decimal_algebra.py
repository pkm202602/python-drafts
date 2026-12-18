


# python-drafts/blob/7-11-17-12-2026/miscellaneous/roots/root_combined_v3_prime_decimal_algebra.py  
# root_combined_v3_prime_decimal_algebra.py 

# Final name: python-draft/miscellaneous/roots/root_combined_v3_prime_decimal_algebra.py 

""" 
Script Description,    Recommended Filename,                             Why This Works ;
1. Prime Factorization (Previous), root_prime_factorization.py	        ,Clearly identifies the single algorithm.
2. Decimal Long-Division,          root_decimal_long_division.py        ,Matches the [concept]_[method] pattern of the first script.
3. Combined Menu (2 Modes),        root_combined_v2.py                  ,Indicates it merges the first 2 methods. (Use root_combined_v2_buggy.py if keeping the broken copy).
4. Fixed Combined Menu (2 Modes),  root_combined_v2_fixed.py (or just overwrite root_combined_v2.py),      Marks the clean, working version of the 2-mode menu.
5. Combined Menu (3 Modes),        root_combined_v3_algebra.py          ,Shows it's version 3 and highlights the new algebra feature.
6. Combined Menu (4 Modes),        root_combined_v4_fractions.py (or root.py)      ,Since this is your complete, all-in-one version, it deserves either the v4 tag or the main root.py name.
""" 
""" 
combine 3: 
three modes: whole numbers, decimals and algebra variables, 

This downloadable script merges the three requested modes into one clean interactive menu:
• Mode 1 (Whole Numbers): Draws the prime division ladder and groups factors for any \(n\)-th root.
• Mode 2 (Decimal Numbers): Walks through pair-by-pair long division and prints a hardcopy bracket layout.
• Mode 3 (Algebra Variables): Splits coefficients and variable exponents (such as 72x^5y^4 or 16a^7b^3) using the quotient-remainder rule.
""" 

from decimal import Decimal, getcontext
import math
import re

# Set high precision for exact decimal string parsing
getcontext().prec = 50


# ==============================================================================
# SHARED HELPER: PRIME FACTORIZATION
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


def format_root_symbol(root_index):
    if root_index == 2:
        return "√"
    if root_index == 3:
        return "∛"
    return f"{root_index}√"


# ==============================================================================
# MODE 1: WHOLE NUMBERS (Prime Factorization Method for nth Roots)
# ==============================================================================
def explain_prime_factor_root(number, root_index=2):
    print("\n" + "=" * 64)
    print(f"MODE 1: PRIME FACTORIZATION ({root_index}-th root of {number})")
    print("=" * 64)

    if root_index < 2:
        print("Error: Root index must be 2 or higher.")
        return

    if number < 0 and root_index % 2 == 0:
        print("Error: Cannot find an even root of a negative number in real numbers.")
        return

    is_negative = number < 0
    abs_num = abs(number)
    root_label = format_root_symbol(root_index)

    if abs_num in (0, 1):
        print(f"\nStep 1: {root_label}({number}) = {number}")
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

    print(f"\n--- STEP 2: Group Identical Factors in Sets of {root_index} ---")
    print(f"Circle or bracket every {root_index} matching numbers inside the root:\n")
    print(f"  {root_label}({abs_num}) = {root_label}( {' × '.join(groups_display)} )")

    # Step 3: Move Complete Groups Outside
    print("\n--- STEP 3: Bring One Number Outside per Group ---")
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
        print(f"  No complete groups of {root_index} found. Nothing moves outside.")

    # Step 4: Final Answer
    print("\n--- STEP 4: Multiply to Write Final Answer ---")
    sign = "-" if is_negative else ""
    decimal_est = round((-1 if is_negative else 1) * (abs_num ** (1 / root_index)), 4)

    if inside_val == 1:
        print(f"  Exact Answer = {sign}{outside_val}")
    elif outside_val == 1:
        print(f"  Simplified Radical = {sign}{root_label}({inside_val}) (cannot be simplified further)")
        print(f"  Decimal Approximation ≈ {decimal_est}")
    else:
        print(f"  Simplified Radical = {sign}{outside_val}{root_label}({inside_val})")
        print(f"  Decimal Approximation ≈ {decimal_est}")

    print("=" * 64 + "\n")


# ==============================================================================
# MODE 2: DECIMAL NUMBERS (Long-Division Method for Square Roots)
# ==============================================================================
def explain_decimal_sqrt(num_str, decimal_places=3):
    print("\n" + "=" * 64)
    print(f"MODE 2: LONG DIVISION SQUARE ROOT √({num_str})")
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
        print("Step 1: √(0) = 0")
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
            print("\n  [!] Crossed the decimal point -> Write '.' in the top answer.")

        pair_val = int(pair_str)
        dividend = remainder * 100 + pair_val

        print(f"\n  Sub-step {step + 1} (Pair '{pair_str}'):")
        if step == 0:
            x = 0
            while (x + 1) * (x + 1) <= dividend:
                x += 1
            divisor = x
            product = x * x
            print(f"  • Largest 'x' where (x × x) ≤ {dividend}:  {x} × {x} = {product}")
        else:
            doubled = current_quotient * 2
            x = 0
            while (doubled * 10 + (x + 1)) * (x + 1) <= dividend:
                x += 1
            divisor = doubled * 10 + x
            product = divisor * x
            print(f"  • Bring down '{pair_str}' -> New dividend is {dividend}")
            print(f"  • Double top answer ({current_quotient} × 2 = {doubled})")
            print(f"  • Find 'x' so ({doubled}x × x) ≤ {dividend}:  {divisor} × {x} = {product}")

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
# MODE 3: ALGEBRA VARIABLES (Monomials like 72x^5y^4)
# ==============================================================================
def format_term(var, exp):
    if exp == 0:
        return ""
    return var if exp == 1 else f"{var}^{exp}"


def explain_algebra_root(expr_str, root_index=2):
    print("\n" + "=" * 64)
    print(f"MODE 3: ALGEBRA VARIABLE ROOT ({root_index}-th root of {expr_str})")
    print("=" * 64)

    if root_index < 2:
        print("Error: Root index must be 2 or higher.")
        return

    cleaned = expr_str.replace(" ", "")
    match = re.match(r"^([+-]?\d*)([a-zA-Z0-9^]*)$", cleaned)
    if not match or not cleaned:
        print("Error: Invalid expression format. Try something like 72x^5y^4 or 16a^7b^3.")
        return

    coeff_str, vars_str = match.groups()
    if coeff_str in ("", "+"):
        coeff = 1
    elif coeff_str == "-":
        coeff = -1
    else:
        coeff = int(coeff_str)

    if coeff < 0 and root_index % 2 == 0:
        print("Error: Cannot simplify an even root of a negative coefficient in real numbers.")
        return

    var_matches = re.findall(r"([a-zA-Z])(?:\^(\d+))?", vars_str)
    if vars_str and not var_matches:
        print("Error: Invalid variable format. Use formats like x^5y^4.")
        return

    var_exps = {}
    for var, exp_str in var_matches:
        exp = int(exp_str) if exp_str else 1
        var_exps[var] = var_exps.get(var, 0) + exp

    is_neg = coeff < 0
    abs_coeff = abs(coeff)
    root_label = format_root_symbol(root_index)

    # Step 1: Split Number and Variables
    print("\n--- STEP 1: Split the Number and Each Variable ---")
    parts = []
    if abs_coeff != 1 or not var_exps:
        parts.append(f"{root_label}({abs_coeff})")
    for v, e in var_exps.items():
        parts.append(f"{root_label}({format_term(v, e)})")
    print(f"  Rewrite as separate roots:  {' × '.join(parts)}")

    # Step 2: Factor the Number (Coefficient)
    out_coeff = 1
    in_coeff = 1
    if abs_coeff > 1:
        print(f"\n--- STEP 2: Factor the Number ({abs_coeff}) ---")
        factors, _ = get_prime_division_steps(abs_coeff)
        print(f"  Prime factors: {abs_coeff} = {' × '.join(map(str, factors))}")

        counts = {}
        for f in factors:
            counts[f] = counts.get(f, 0) + 1

        out_list, in_list = [], []
        for p, c in counts.items():
            out_list.extend([p] * (c // root_index))
            in_list.extend([p] * (c % root_index))

        out_coeff = math.prod(out_list) if out_list else 1
        in_coeff = math.prod(in_list) if in_list else 1
        print(f"  Groups of {root_index} outside: {out_coeff}  |  Leftover inside: {in_coeff}")
    else:
        print("\n--- STEP 2: Coefficient Check ---")
        print("  Coefficient is 1 (no number factoring needed).")

    # Step 3: Divide Variable Exponents by Root Index
    out_vars = []
    in_vars = []
    if var_exps:
        print(f"\n--- STEP 3: Divide Variable Exponents by {root_index} ---")
        print("  Rule: Quotient goes OUTSIDE the root, Remainder stays INSIDE.")
        for v, e in var_exps.items():
            quotient = e // root_index
            remainder = e % root_index

            out_term = format_term(v, quotient)
            in_term = format_term(v, remainder)

            if out_term:
                out_vars.append(out_term)
            if in_term:
                in_vars.append(in_term)

            print(f"  • For {format_term(v, e)}:  {e} ÷ {root_index} = {quotient} with remainder {remainder}")
            print(f"    -> Outside: {out_term or 'none'}   |   Inside: {in_term or 'none'}")

    # Step 4: Write Final Simplified Expression
    print("\n--- STEP 4: Write the Final Simplified Expression ---")
    sign = "-" if is_neg else ""

    outside_str = ""
    if out_coeff > 1 or not out_vars:
        outside_str += str(out_coeff)
    outside_str += "".join(out_vars)

    inside_str = ""
    if in_coeff > 1:
        inside_str += str(in_coeff)
    inside_str += "".join(in_vars)

    if not inside_str:
        final_ans = f"{sign}{outside_str}"
    elif outside_str == "1":
        final_ans = f"{sign}{root_label}({inside_str})"
    else:
        final_ans = f"{sign}{outside_str}{root_label}({inside_str})"

    print(f"  Final Answer = {final_ans}")
    if root_index % 2 == 0 and out_vars:
        print("  (Note: If variables can be negative, use absolute value bars around odd-powered variables outside.)")
    print("=" * 64 + "\n")


# ==============================================================================
# MAIN INTERACTIVE MENU
# ==============================================================================
def main():
    while True:
        print("\n" + "*" * 58)
        print("        MANUAL STEP-BY-STEP ROOT CALCULATOR (root.py)")
        print("*" * 58)
        print("1. Whole Numbers     (Prime Factorization Ladder, nth roots)")
        print("2. Decimal Numbers   (Long-Division Square Root Bracket)")
        print("3. Algebra Variables (Monomials like 72x^5y^4)")
        print("4. Exit")
        print("*" * 58)

        choice = input("Choose a mode (1, 2, 3, or 4): ").strip()

        if choice == "1":
            try:
                num = int(input("Enter a whole number (e.g., 72 or 216): ").strip())
                idx_input = input("Enter root index (2 for square, 3 for cube, default 2): ").strip()
                idx = int(idx_input) if idx_input else 2
                explain_prime_factor_root(num, idx)
            except ValueError:
                print("\n[!] Error: Please enter valid whole numbers for Mode 1.")

        elif choice == "2":
            user_num = input("Enter a decimal or whole number (e.g., 152.2756 or 5): ").strip()
            places_input = input("Decimal places if not exact (default 3): ").strip()
            places = int(places_input) if places_input.isdigit() else 3
            explain_decimal_sqrt(user_num, places)

        elif choice == "3":
            expr = input("Enter algebraic expression (e.g., 72x^5y^4 or 16a^7b^3): ").strip()
            idx_input = input("Enter root index (default 2 for square root): ").strip()
            idx = int(idx_input) if idx_input.isdigit() else 2
            explain_algebra_root(expr, idx)

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("\n[!] Invalid option. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()




