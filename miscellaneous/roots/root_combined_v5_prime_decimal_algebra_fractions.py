
# python-drafts/blob/7-11-17-12-2026/miscellaneous/roots/root_combined_v5_prime_decimal_algebra_fractions.py    
# root_combined_v5_prime_decimal_algebra_fractions.py

# Final name: python-draft/miscellaneous/roots/root_combined_v5_prime_decimal_algebra_fractions.py 

""" 
Script Description,    Recommended Filename,                             Why This Works ;
1. Prime Factorization (Previous), root_prime_factorization.py	        ,Clearly identifies the single algorithm.
2. Decimal Long-Division,          root_decimal_long_division.py        ,Matches the [concept]_[method] pattern of the first script.
3. Combined Menu (2 Modes),        root_combined_v2.py                  ,Indicates it merges the first 2 methods. (Use root_combined_v2_buggy.py if keeping the broken copy).
4. Fixed Combined Menu (2 Modes),  root_combined_v2_fixed.py (or just overwrite root_combined_v2.py),      Marks the clean, working version of the 2-mode menu.
5. Combined Menu (3 Modes),        root_combined_v3_algebra.py          ,Shows it's version 3 and highlights the new algebra feature.
6. Combined Menu (4 Modes),        root_combined_v4_fractions.py (or root.py)      ,Since this is your complete, all-in-one version, it deserves either the v4 tag or the main root.py name.
7. Combined Menu (4 sep Modes),    root_combined_v5_fractions.py (or root.py)      ,Since this is complete , has option for 4 seperate modes , the previous has 3 options ,last option having both algebra and fractions .
""" 
""" 
combine 4: 
four modes: whole numbers, decimals and algebra variables, AND fraction roots like root of (18xCUBE/25ySQUARE)


Here is your file: root.py.
This complete script combines all four modes into a single interactive menu:
• Mode 1 (Whole Numbers): Draws the prime division ladder and groups factors for any \(n\)-th root.
• Mode 2 (Decimal Numbers): Shows pair-by-pair long division with a hardcopy bracket diagram.
• Mode 3 (Algebra Variables): Splits coefficients and divides variable exponents (e.g., 72x^5y^4).
• Mode 4 (Fraction Roots): Reduces fractions inside the radical, splits numerator and denominator roots, and rationalizes the denominator automatically (e.g., 18x^3/25y^2 \(\rightarrow \frac{3x\sqrt{2x}}{5y}\)).


THE FILE IS NOT DOWNLOADABLE; '
This complete, downloadable Python script combines all four modes into a single interactive menu:
• Mode 1 (Whole Numbers): Draws the prime division ladder and groups factors for any \(n\)-th root.
• Mode 2 (Decimal Numbers): Shows pair-by-pair long division with a hardcopy bracket diagram.
• Mode 3 (Algebra Variables): Splits coefficients and divides variable exponents (e.g., 72x^5y^4).
• Mode 4 (Fraction Roots): Reduces fractions inside the radical, splits top and bottom roots, and rationalizes the denominator automatically (e.g., 18x^3/25y^2 \(\rightarrow \frac{3x\sqrt{2x}}{5y}\)).  
                                                            3x.rootOf(2x)
                                                     -------------------
                                                             5y
""" 

from decimal import Decimal, getcontext
import math
import re

getcontext().prec = 50


# ==============================================================================
# SHARED HELPER FUNCTIONS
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


def format_term(var, exp):
    if exp == 0:
        return ""
    return var if exp == 1 else f"{var}^{exp}"


def get_root_label(root_index):
    if root_index == 2:
        return "√"
    elif root_index == 3:
        return "∛"
    return f"{root_index}√"


def parse_monomial(expr_str):
    cleaned = expr_str.replace(" ", "")
    match = re.match(r"^([+-]?\d*)(.*)$", cleaned)
    if not match:
        return None, None

    coeff_str, vars_str = match.groups()
    if coeff_str in ("", "+"):
        coeff = 1
    elif coeff_str == "-":
        coeff = -1
    else:
        coeff = int(coeff_str)

    var_matches = re.findall(r"([a-zA-Z])(?:\^(\d+))?", vars_str)
    # Check if there are leftover invalid characters
    reconstructed = "".join(
        f"{v}^{e}" if e else v for v, e in var_matches
    )
    if reconstructed != vars_str:
        return None, None

    var_exps = {}
    for var, exp_str in var_matches:
        exp = int(exp_str) if exp_str else 1
        var_exps[var] = var_exps.get(var, 0) + exp

    return coeff, var_exps


def simplify_monomial_data(abs_coeff, var_exps, root_index):
    factors, _ = get_prime_division_steps(abs_coeff) if abs_coeff > 1 else ([], [])
    counts = {}
    for f in factors:
        counts[f] = counts.get(f, 0) + 1

    out_c_list = []
    in_c_list = []
    for p, c in counts.items():
        out_c_list.extend([p] * (c // root_index))
        in_c_list.extend([p] * (c % root_index))

    out_coeff = math.prod(out_c_list) if out_c_list else 1
    in_coeff = math.prod(in_c_list) if in_c_list else 1

    out_vars = {}
    in_vars = {}
    for v, e in var_exps.items():
        q = e // root_index
        r = e % root_index
        if q > 0:
            out_vars[v] = q
        if r > 0:
            in_vars[v] = r

    return out_coeff, out_vars, in_coeff, in_vars


def build_monomial_str(coeff, var_exps, show_one_if_empty=True):
    var_part = "".join(format_term(v, e) for v, e in var_exps.items())
    if not var_part:
        return str(coeff) if show_one_if_empty else ("" if coeff == 1 else str(coeff))
    if coeff == 1:
        return var_part
    return f"{coeff}{var_part}"


# ==============================================================================
# MODE 1: WHOLE NUMBERS (Prime Factorization Method)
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

    if abs_num in (0, 1):
        print(f"\nStep 1: The {root_index}-th root of {number} is simply {number}.")
        print("=" * 64 + "\n")
        return

    factors, ladder_steps = get_prime_division_steps(abs_num)

    print("\n--- STEP 1: Draw the Prime Division Ladder on Paper ---")
    print("Divide by small prime numbers (2, 3, 5, 7...) until you reach 1:\n")

    max_div_width = max(len(str(d)) for d, _ in ladder_steps)
    max_num_width = len(str(abs_num))

    for div, current_val in ladder_steps:
        print(f"  {str(div).rjust(max_div_width)} │ {current_val}")
        print(f"  {' ' * max_div_width} └─" + "─" * max_num_width)
    print(f"  {' ' * max_div_width}   1\n")

    print(f"  Factors: {abs_num} = {' × '.join(map(str, factors))}")

    counts = {}
    for f in factors:
        counts[f] = counts.get(f, 0) + 1

    outside_numbers, inside_numbers, groups_display = [], [], []
    for prime, count in counts.items():
        for _ in range(count // root_index):
            outside_numbers.append(prime)
            groups_display.append("(" + " × ".join([str(prime)] * root_index) + ")")
        for _ in range(count % root_index):
            inside_numbers.append(prime)
            groups_display.append(str(prime))

    root_label = get_root_label(root_index)

    print(f"\n--- STEP 2: Group Identical Factors in Sets of {root_index} ---")
    print(f"  {root_label}({abs_num}) = {root_label}( {' × '.join(groups_display)} )")

    print("\n--- STEP 3: Move Complete Groups Outside ---")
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
        print(f"  No groups of {root_index} found. Nothing moves outside.")

    print("\n--- STEP 4: Final Answer ---")
    sign = "-" if is_negative else ""
    if inside_val == 1:
        print(f"  Exact Answer = {sign}{outside_val}")
    elif outside_val == 1:
        dec_est = round((-1 if is_negative else 1) * (abs_num ** (1 / root_index)), 4)
        print(f"  Simplified Radical = {sign}{root_label}({inside_val})")
        print(f"  Decimal Approximation ≈ {dec_est}")
    else:
        dec_est = round((-1 if is_negative else 1) * (abs_num ** (1 / root_index)), 4)
        print(f"  Simplified Radical = {sign}{outside_val}{root_label}({inside_val})")
        print(f"  Decimal Approximation ≈ {dec_est}")
    print("=" * 64 + "\n")


# ==============================================================================
# MODE 2: DECIMAL NUMBERS (Long-Division Method)
# ==============================================================================
def explain_decimal_sqrt(num_str, decimal_places=3):
    print("\n" + "=" * 64)
    print(f"MODE 2: DECIMAL LONG-DIVISION SQUARE ROOT: √({num_str})")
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
        print("=" * 64 + "\n")
        return

    int_part, frac_part = num_str.split(".") if "." in num_str else (num_str, "")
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

    print("\n--- STEP 1: Pair Digits in Groups of 2 ---")
    print("• Move LEFT from the decimal point for whole numbers.")
    print("• Move RIGHT from the decimal point for decimals.")
    print(f"  Paired setup:  {paired_display}")

    all_pairs = int_pairs + frac_pairs
    decimal_index = len(int_pairs)
    quotient_digits, history_lines = [], []
    remainder = current_quotient = 0

    print("\n--- STEP 2: Solve Pair by Pair ---")
    for step, pair_str in enumerate(all_pairs):
        if step == decimal_index:
            quotient_digits.append(".")
            print("\n  [!] Crossed decimal point -> Write '.' in top answer.")

        dividend = remainder * 100 + int(pair_str)
        print(f"\n  Sub-step {step + 1} (Pair '{pair_str}'):")
        if step == 0:
            x = 0
            while (x + 1) * (x + 1) <= dividend:
                x += 1
            divisor, product = x, x * x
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
        history_lines.append((divisor, x, dividend, product, remainder))

        print(f"  • Subtract: {dividend} - {product} = {remainder}")
        print(f"  • Top answer so far: {''.join(quotient_digits)}")

        if remainder == 0 and step >= decimal_index - 1:
            if all(p == "00" for p in all_pairs[step + 1 :]):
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
# MODE 3: ALGEBRA VARIABLES (Monomial Expressions)
# ==============================================================================
def explain_algebra_root(expr_str, root_index=2):
    print("\n" + "=" * 64)
    print(f"MODE 3: ALGEBRAIC VARIABLE ROOT ({root_index}-th root of {expr_str})")
    print("=" * 64)

    if root_index < 2:
        print("Error: Root index must be 2 or higher.")
        return

    coeff, var_exps = parse_monomial(expr_str)
    if coeff is None:
        print("Error: Invalid format. Use format like 72x^5y^4 or 16a^7b^3.")
        return

    if coeff < 0 and root_index % 2 == 0:
        print("Error: Cannot simplify an even root of a negative coefficient in real numbers.")
        return

    is_neg = coeff < 0
    abs_coeff = abs(coeff)
    root_label = get_root_label(root_index)

    print("\n--- STEP 1: Split the Number and Each Variable ---")
    parts = []
    if abs_coeff != 1 or not var_exps:
        parts.append(f"{root_label}({abs_coeff})")
    for v, e in var_exps.items():
        parts.append(f"{root_label}({format_term(v, e)})")
    print(f"  Rewrite separately:  {' × '.join(parts)}")

    out_coeff, out_vars, in_coeff, in_vars = simplify_monomial_data(
        abs_coeff, var_exps, root_index
    )

    if abs_coeff > 1:
        factors, _ = get_prime_division_steps(abs_coeff)
        print(f"\n--- STEP 2: Factor the Number ({abs_coeff}) ---")
        print(f"  Prime factors: {abs_coeff} = {' × '.join(map(str, factors))}")
        print(f"  Groups of {root_index} outside: {out_coeff}  |  Leftover inside: {in_coeff}")
    else:
        print("\n--- STEP 2: Coefficient Check ---\n  Coefficient is 1.")

    if var_exps:
        print(f"\n--- STEP 3: Divide Variable Exponents by {root_index} ---")
        print("  Rule: Quotient goes OUTSIDE the root, Remainder stays INSIDE.")
        for v, e in var_exps.items():
            q, r = e // root_index, e % root_index
            print(f"  • {format_term(v, e)}:  {e} ÷ {root_index} = {q} remainder {r}")
            print(f"    -> Outside: {format_term(v, q) or 'none'}   |   Inside: {format_term(v, r) or 'none'}")

    print("\n--- STEP 4: Write Final Simplified Expression ---")
    sign = "-" if is_neg else ""
    outside_str = build_monomial_str(out_coeff, out_vars, show_one_if_empty=True)
    inside_str = build_monomial_str(in_coeff, in_vars, show_one_if_empty=False)

    if not inside_str:
        final_ans = f"{sign}{outside_str}"
    elif outside_str == "1":
        final_ans = f"{sign}{root_label}({inside_str})"
    else:
        final_ans = f"{sign}{outside_str}{root_label}({inside_str})"

    print(f"  Final Answer = {final_ans}")
    print("=" * 64 + "\n")


# ==============================================================================
# MODE 4: FRACTION ROOTS (With Automatic Denominator Rationalization)
# ==============================================================================
def explain_fraction_root(frac_str, root_index=2):
    print("\n" + "=" * 64)
    print(f"MODE 4: FRACTION ROOT ({root_index}-th root of {frac_str})")
    print("=" * 64)

    if "/" not in frac_str:
        print("Error: Please enter a fraction with '/' (e.g., 18x^3/25y^2).")
        return

    num_raw, den_raw = frac_str.split("/", 1)
    num_c, num_v = parse_monomial(num_raw)
    den_c, den_v = parse_monomial(den_raw)

    if num_c is None or den_c is None or den_c == 0:
        print("Error: Invalid numerator or denominator format.")
        return

    is_neg = (num_c < 0) ^ (den_c < 0)
    if is_neg and root_index % 2 == 0:
        print("Error: Cannot simplify an even root of a negative fraction in real numbers.")
        return

    num_c, den_c = abs(num_c), abs(den_c)
    root_label = get_root_label(root_index)

    # Step 1: Reduce fraction inside the radical first
    g = math.gcd(num_c, den_c)
    num_c //= g
    den_c //= g

    all_vars = set(num_v.keys()) | set(den_v.keys())
    for v in all_vars:
        common = min(num_v.get(v, 0), den_v.get(v, 0))
        if common > 0:
            num_v[v] -= common
            den_v[v] -= common
            if num_v[v] == 0:
                del num_v[v]
            if den_v[v] == 0:
                del den_v[v]

    reduced_num_str = build_monomial_str(num_c, num_v, True)
    reduced_den_str = build_monomial_str(den_c, den_v, True)

    print("\n--- STEP 1: Reduce the Fraction Inside the Root ---")
    print(f"  Reduced inside:  {root_label}( {reduced_num_str} / {reduced_den_str} )")

    # Step 2: Split numerator and denominator roots
    print("\n--- STEP 2: Split Into Top and Bottom Roots ---")
    print(f"  = {root_label}({reduced_num_str}) / {root_label}({reduced_den_str})")

    # Simplify top and bottom separately
    n_out_c, n_out_v, n_in_c, n_in_v = simplify_monomial_data(num_c, num_v, root_index)
    d_out_c, d_out_v, d_in_c, d_in_v = simplify_monomial_data(den_c, den_v, root_index)

    print("\n--- STEP 3: Simplify Top and Bottom Roots ---")
    top_out_s = build_monomial_str(n_out_c, n_out_v, True)
    top_in_s = build_monomial_str(n_in_c, n_in_v, False)
    bot_out_s = build_monomial_str(d_out_c, d_out_v, True)
    bot_in_s = build_monomial_str(d_in_c, d_in_v, False)

    top_disp = (
        top_out_s if not top_in_s
        else (f"{root_label}({top_in_s})" if top_out_s == "1" else f"{top_out_s}{root_label}({top_in_s})")
    )
    bot_disp = (
        bot_out_s if not bot_in_s
        else (f"{root_label}({bot_in_s})" if bot_out_s == "1" else f"{bot_out_s}{root_label}({bot_in_s})")
    )
    print(f"  = {top_disp} / {bot_disp}")

    # Step 4: Rationalize the denominator if anything remains inside bottom root
    if bot_in_s:
        print("\n--- STEP 4: Rationalize the Denominator ---")
        print("  Goal: Eliminate any root left in the denominator.")

        # Determine multiplier needed so bottom powers become multiples of root_index
        factors, _ = get_prime_division_steps(d_in_c) if d_in_c > 1 else ([], [])
        counts = {}
        for f in factors:
            counts[f] = counts.get(f, 0) + 1

        mult_c = 1
        for p, c in counts.items():
            needed = (root_index - (c % root_index)) % root_index
            mult_c *= p ** needed

        mult_v = {}
        for v, e in d_in_v.items():
            needed = (root_index - (e % root_index)) % root_index
            if needed > 0:
                mult_v[v] = needed

        mult_str = build_monomial_str(mult_c, mult_v, True)
        print(f"  • Multiply top and bottom by {root_label}({mult_str})")

        # Combine inside top
        new_n_in_c = n_in_c * mult_c
        new_n_in_v = dict(n_in_v)
        for v, e in mult_v.items():
            new_n_in_v[v] = new_n_in_v.get(v, 0) + e

        # Simplify new numerator inside in case factors formed a complete group
        extra_out_c, extra_out_v, final_n_in_c, final_n_in_v = simplify_monomial_data(
            new_n_in_c, new_n_in_v, root_index
        )
        final_n_out_c = n_out_c * extra_out_c
        final_n_out_v = dict(n_out_v)
        for v, e in extra_out_v.items():
            final_n_out_v[v] = final_n_out_v.get(v, 0) + e

        # Bottom root clears completely
        cleared_c = round((d_in_c * mult_c) ** (1 / root_index))
        final_d_out_c = d_out_c * cleared_c
        final_d_out_v = dict(d_out_v)
        for v, e in d_in_v.items():
            cleared_exp = (e + mult_v.get(v, 0)) // root_index
            final_d_out_v[v] = final_d_out_v.get(v, 0) + cleared_exp
    else:
        print("\n--- STEP 4: Rationalization Check ---")
        print("  Denominator has no root left. No rationalization needed!")
        final_n_out_c, final_n_out_v = n_out_c, n_out_v
        final_n_in_c, final_n_in_v = n_in_c, n_in_v
        final_d_out_c, final_d_out_v = d_out_c, d_out_v

    # Final integer GCD reduction between outside numerator and denominator
    final_gcd = math.gcd(final_n_out_c, final_d_out_c)
    final_n_out_c //= final_gcd
    final_d_out_c //= final_gcd

    final_top_out = build_monomial_str(final_n_out_c, final_n_out_v, True)
    final_top_in = build_monomial_str(final_n_in_c, final_n_in_v, False)
    final_bot = build_monomial_str(final_d_out_c, final_d_out_v, True)

    if not final_top_in:
        numerator_final = final_top_out
    elif final_top_out == "1":
        numerator_final = f"{root_label}({final_top_in})"
    else:
        numerator_final = f"{final_top_out}{root_label}({final_top_in})"

    sign = "-" if is_neg else ""
    print("\n--- STEP 5: Final Simplified Answer ---")
    if final_bot == "1":
        print(f"  Final Answer = {sign}{numerator_final}")
    else:
        print(f"  Final Answer = {sign}({numerator_final}) / ({final_bot})")
    print("=" * 64 + "\n")


# ==============================================================================
# MAIN INTERACTIVE MENU
# ==============================================================================
def main():
    while True:
        print("\n" + "*" * 60)
        print("       COMPLETE STEP-BY-STEP ROOT CALCULATOR (root.py)")
        print("*" * 60)
        print("1. Whole Numbers      (Prime Factorization Ladder)")
        print("2. Decimal Numbers    (Pair-by-Pair Long Division)")
        print("3. Algebra Variables  (Exponents like 72x^5y^4)")
        print("4. Fraction Roots     (Like 18x^3/25y^2 with rationalization)")
        print("5. Exit")
        print("*" * 60)

        choice = input("Choose a mode (1 - 5): ").strip()

        if choice == "1":
            try:
                num = int(input("Enter a whole number (e.g., 72 or 216): ").strip())
                idx_in = input("Enter root index (default 2 for square root): ").strip()
                idx = int(idx_in) if idx_in else 2
                explain_prime_factor_root(num, idx)
            except ValueError:
                print("\n[!] Error: Please enter valid whole numbers.")

        elif choice == "2":
            user_num = input("Enter a decimal or whole number (e.g., 152.2756): ").strip()
            places_in = input("Decimal places if not exact (default 3): ").strip()
            places = int(places_in) if places_in.isdigit() else 3
            explain_decimal_sqrt(user_num, places)

        elif choice == "3":
            expr = input("Enter algebraic expression (e.g., 72x^5y^4): ").strip()
            idx_in = input("Enter root index (default 2 for square root): ").strip()
            idx = int(idx_in) if idx_in.isdigit() else 2
            explain_algebra_root(expr, idx)

        elif choice == "4":
            frac = input("Enter fraction inside root (e.g., 18x^3/25y^2): ").strip()
            idx_in = input("Enter root index (default 2 for square root): ").strip()
            idx = int(idx_in) if idx_in.isdigit() else 2
            explain_fraction_root(frac, idx)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("\n[!] Invalid option. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()

