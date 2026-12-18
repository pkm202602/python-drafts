

# python-drafts/blob/7-11-17-12-2026/miscellaneous/roots/root_combined_v4_prime_decimal_algebra_fractions.py  
# root_combined_v4_prime_decimal_algebra_fractions.py 

# Final name: python-draft/miscellaneous/roots/root_combined_v4_prime_decimal_algebra_fractions.py 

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
COMBINE 4: prime_decimal_algebra_fractions 
Prime factorization ladder , Long-division method , Variables like 72x^5y^4  or 18x^3/25y^2 ; means 3 options instead of 4 . 
""" 

from decimal import Decimal, getcontext
import math
import re

# Set high precision for exact decimal string parsing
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


def get_root_symbol(root_index):
    if root_index == 2:
        return "√"
    elif root_index == 3:
        return "∛"
    return f"{root_index}√"


def parse_monomial(expr_str):
    """Parses a single term like '18x^3y^2' into (coefficient, {var: exp})."""
    cleaned = expr_str.replace(" ", "")
    match = re.match(r"^([+-]?\d*)(.*)$", cleaned)
    if not match:
        raise ValueError("Invalid term format.")

    coeff_str, vars_str = match.groups()
    if coeff_str in ("", "+"):
        coeff = 1
    elif coeff_str == "-":
        coeff = -1
    else:
        coeff = int(coeff_str)

    var_matches = re.findall(r"([a-zA-Z])(?:\^(\d+))?", vars_str)
    # Check if there are invalid leftover characters
    reconstructed = "".join(
        f"{v}^{e}" if e else v for v, e in var_matches
    )
    if reconstructed != vars_str:
        raise ValueError(f"Could not parse variables in '{expr_str}'. Use format like 18x^3y^2.")

    var_exps = {}
    for var, exp_str in var_matches:
        exp = int(exp_str) if exp_str else 1
        var_exps[var] = var_exps.get(var, 0) + exp

    return coeff, var_exps


def simplify_monomial_parts(abs_coeff, var_exps, root_index):
    """Returns (out_coeff, in_coeff, out_vars_dict, in_vars_dict)."""
    factors, _ = get_prime_division_steps(abs_coeff)
    counts = {}
    for f in factors:
        counts[f] = counts.get(f, 0) + 1

    out_list, in_list = [], []
    for p, c in counts.items():
        out_list.extend([p] * (c // root_index))
        in_list.extend([p] * (c % root_index))

    out_coeff = math.prod(out_list) if out_list else 1
    in_coeff = math.prod(in_list) if in_list else 1

    out_vars, in_vars = {}, {}
    for v, e in var_exps.items():
        q = e // root_index
        r = e % root_index
        if q > 0:
            out_vars[v] = q
        if r > 0:
            in_vars[v] = r

    return out_coeff, in_coeff, out_vars, in_vars


def build_monomial_str(coeff, var_dict, show_one_if_empty=True):
    var_part = "".join(format_term(v, e) for v, e in var_dict.items())
    if coeff == 1 and var_part:
        return var_part
    if coeff == 1 and not var_part:
        return "1" if show_one_if_empty else ""
    return f"{coeff}{var_part}"


# ==============================================================================
# MODE 1: WHOLE NUMBERS (Prime Factorization + ASCII Division Ladder)
# ==============================================================================
def explain_prime_factor_root(number, root_index=2):
    print("\n" + "=" * 66)
    print(f"MODE 1: PRIME FACTORIZATION GUIDE ({root_index}-th root of {number})")
    print("=" * 66)

    if root_index < 2:
        print("Error: Root index must be 2 or higher.")
        return

    if number < 0 and root_index % 2 == 0:
        print("Error: Cannot find an even root of a negative number in real numbers.")
        return

    is_negative = number < 0
    abs_num = abs(number)
    root_label = get_root_symbol(root_index)

    if abs_num in (0, 1):
        print(f"\nStep 1: {root_label}({number}) = {number}")
        print("=" * 66 + "\n")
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

    print(f"  Prime factors:  {abs_num} = {' × '.join(map(str, factors))}")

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

    print(f"\n--- STEP 2: Group Identical Factors in Sets of {root_index} ---")
    print(f"  {root_label}({abs_num}) = {root_label}( {' × '.join(groups_display)} )")

    print(f"\n--- STEP 3: Bring One Number Outside per Group ---")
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

    print("\n--- STEP 4: Final Answer ---")
    sign = "-" if is_negative else ""
    if inside_val == 1:
        print(f"  Exact Answer = {sign}{outside_val}")
    elif outside_val == 1:
        decimal_est = round((-1 if is_negative else 1) * (abs_num ** (1 / root_index)), 4)
        print(f"  Simplified Radical = {sign}{root_label}({inside_val})")
        print(f"  Decimal Approximation ≈ {decimal_est}")
    else:
        decimal_est = round((-1 if is_negative else 1) * (abs_num ** (1 / root_index)), 4)
        print(f"  Simplified Radical = {sign}{outside_val}{root_label}({inside_val})")
        print(f"  Decimal Approximation ≈ {decimal_est}")

    print("=" * 66 + "\n")


# ==============================================================================
# MODE 2: DECIMALS (Long-Division Square Root + Hardcopy Bracket Art)
# ==============================================================================
def explain_decimal_sqrt(num_str, decimal_places=3):
    print("\n" + "=" * 66)
    print(f"MODE 2: MANUAL LONG DIVISION SQUARE ROOT: √({num_str})")
    print("=" * 66)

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
        print("=" * 66 + "\n")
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

    print("\n--- STEP 1: Pair the Digits in Groups of 2 ---")
    print("• Move LEFT from decimal point for whole digits, RIGHT for decimals.")
    print(f"  Paired setup:  {paired_display}")

    all_pairs = int_pairs + frac_pairs
    decimal_index = len(int_pairs)
    quotient_digits, history_lines = [], []
    remainder = current_quotient = 0

    print("\n--- STEP 2: Solve Pair by Pair ---")
    for step, pair_str in enumerate(all_pairs):
        if step == decimal_index:
            quotient_digits.append(".")
            print("\n  [!] Crossed decimal point -> Place '.' in top answer.")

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
        print(f"  • Subtract: {dividend} - {product} = {remainder}")
        print(f"  • Top answer so far: {''.join(quotient_digits)}")
        history_lines.append((divisor, x, dividend, product, remainder))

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

    print("\n" + "=" * 66)
    print(f"FINAL ANSWER: √({num_str}) = {final_ans}")
    print("=" * 66 + "\n")


# ==============================================================================
# MODE 3: ALGEBRAIC VARIABLES & FRACTIONS (Including Rationalizing Denominator)
# ==============================================================================
def explain_fraction_algebra_root(num_str, den_str, root_index=2):
    root_label = get_root_symbol(root_index)
    print("\n" + "=" * 66)
    print(f"MODE 3B: ALGEBRAIC FRACTION ROOT: {root_label}( ({num_str}) / ({den_str}) )")
    print("=" * 66)

    try:
        num_coeff, num_vars = parse_monomial(num_str)
        den_coeff, den_vars = parse_monomial(den_str)
    except ValueError as e:
        print(f"Error: {e}")
        return

    if den_coeff == 0:
        print("Error: Denominator cannot be zero.")
        return

    # Handle signs
    is_neg = (num_coeff < 0) ^ (den_coeff < 0)
    num_coeff = abs(num_coeff)
    den_coeff = abs(den_coeff)

    if is_neg and root_index % 2 == 0:
        print("Error: Cannot simplify an even root of a negative fraction in real numbers.")
        return

    # --- STEP 1: Reduce the Fraction Inside the Radical First ---
    print("\n--- STEP 1: Simplify the Fraction Inside the Root First ---")
    gcd_val = math.gcd(num_coeff, den_coeff)
    num_coeff //= gcd_val
    den_coeff //= gcd_val

    all_vars = sorted(set(num_vars.keys()) | set(den_vars.keys()))
    for v in all_vars:
        n_exp = num_vars.get(v, 0)
        d_exp = den_vars.get(v, 0)
        common = min(n_exp, d_exp)
        if common > 0:
            if n_exp - common > 0:
                num_vars[v] = n_exp - common
            else:
                num_vars.pop(v, None)
            if d_exp - common > 0:
                den_vars[v] = d_exp - common
            else:
                den_vars.pop(v, None)

    reduced_num_str = build_monomial_str(num_coeff, num_vars)
    reduced_den_str = build_monomial_str(den_coeff, den_vars)
    print(f"  Cancel common factors -> {root_label}( {reduced_num_str} / {reduced_den_str} )")

    # --- STEP 2: Split into Top Root and Bottom Root ---
    print("\n--- STEP 2: Split Into Numerator Root and Denominator Root ---")
    print(f"  = {root_label}({reduced_num_str}) / {root_label}({reduced_den_str})")

    # --- STEP 3: Simplify Top and Bottom Separately ---
    print(f"\n--- STEP 3: Simplify Top & Bottom (Divide Exponents by {root_index}) ---")
    n_out_c, n_in_c, n_out_v, n_in_v = simplify_monomial_parts(num_coeff, num_vars, root_index)
    d_out_c, d_in_c, d_out_v, d_in_v = simplify_monomial_parts(den_coeff, den_vars, root_index)

    n_out_str = build_monomial_str(n_out_c, n_out_v)
    n_in_str = build_monomial_str(n_in_c, n_in_v, show_one_if_empty=False)
    d_out_str = build_monomial_str(d_out_c, d_out_v)
    d_in_str = build_monomial_str(d_in_c, d_in_v, show_one_if_empty=False)

    top_disp = f"{n_out_str}{root_label}({n_in_str})" if n_in_str else n_out_str
    if n_out_str == "1" and n_in_str:
        top_disp = f"{root_label}({n_in_str})"

    bot_disp = f"{d_out_str}{root_label}({d_in_str})" if d_in_str else d_out_str
    if d_out_str == "1" and d_in_str:
        bot_disp = f"{root_label}({d_in_str})"

    print(f"  • Numerator:   {root_label}({reduced_num_str})  ->  {top_disp}")
    print(f"  • Denominator: {root_label}({reduced_den_str})  ->  {bot_disp}")

    # --- STEP 4: Rationalize the Denominator (if a root remains on bottom) ---
    if d_in_str:
        print("\n--- STEP 4: Rationalize the Denominator ---")
        print("  Rule: Multiply top and bottom to clear the remaining root in the denominator.")

        # Determine what is needed to make every factor in denominator reach root_index
        factors, _ = get_prime_division_steps(d_in_c)
        counts = {}
        for f in factors:
            counts[f] = counts.get(f, 0) + 1

        rat_coeff = 1
        for p, c in counts.items():
            needed = (root_index - (c % root_index)) % root_index
            rat_coeff *= p ** needed

        rat_vars = {}
        for v, e in d_in_v.items():
            needed = (root_index - (e % root_index)) % root_index
            if needed > 0:
                rat_vars[v] = needed

        rat_term = build_monomial_str(rat_coeff, rat_vars)
        print(f"  • Multiply numerator and denominator by: {root_label}({rat_term})")

        # Multiply inside numerator root by rat_term
        new_in_c = n_in_c * rat_coeff
        new_in_v = dict(n_in_v)
        for v, e in rat_vars.items():
            new_in_v[v] = new_in_v.get(v, 0) + e

        # Simplify new numerator just in case multiplying created a new group
        extra_out_c, final_in_c, extra_out_v, final_in_v = simplify_monomial_parts(
            new_in_c, new_in_v, root_index
        )
        final_top_out_c = n_out_c * extra_out_c
        final_top_out_v = dict(n_out_v)
        for v, e in extra_out_v.items():
            final_top_out_v[v] = final_top_out_v.get(v, 0) + e

        # Denominator inside becomes a full group and exits completely
        cleared_c = round((d_in_c * rat_coeff) ** (1 / root_index))
        final_bot_c = d_out_c * cleared_c
        final_bot_v = dict(d_out_v)
        for v, e in d_in_v.items():
            total_e = e + rat_vars.get(v, 0)
            final_bot_v[v] = final_bot_v.get(v, 0) + (total_e // root_index)

        # Cancel any final outer GCD between top outside coeff and bottom coeff
        outer_gcd = math.gcd(final_top_out_c, final_bot_c)
        final_top_out_c //= outer_gcd
        final_bot_c //= outer_gcd

        final_top_out_str = build_monomial_str(final_top_out_c, final_top_out_v)
        final_in_str = build_monomial_str(final_in_c, final_in_v, show_one_if_empty=False)
        final_bot_str = build_monomial_str(final_bot_c, final_bot_v)

        if final_in_str:
            if final_top_out_str == "1":
                final_num = f"{root_label}({final_in_str})"
            else:
                final_num = f"{final_top_out_str}{root_label}({final_in_str})"
        else:
            final_num = final_top_out_str

        sign = "-" if is_neg else ""
        print("\n--- STEP 5: Write Final Simplified Fraction ---")
        if final_bot_str == "1":
            print(f"  Final Answer = {sign}{final_num}")
        else:
            print(f"  Final Answer = {sign}({final_num}) / ({final_bot_str})")
    else:
        # Denominator simplified cleanly with no radical left
        outer_gcd = math.gcd(n_out_c, d_out_c)
        n_out_c //= outer_gcd
        d_out_c //= outer_gcd

        final_top_out_str = build_monomial_str(n_out_c, n_out_v)
        final_bot_str = build_monomial_str(d_out_c, d_out_v)

        if n_in_str:
            if final_top_out_str == "1":
                final_num = f"{root_label}({n_in_str})"
            else:
                final_num = f"{final_top_out_str}{root_label}({n_in_str})"
        else:
            final_num = final_top_out_str

        sign = "-" if is_neg else ""
        print("\n--- STEP 4: Write Final Simplified Fraction ---")
        if final_bot_str == "1":
            print(f"  Final Answer = {sign}{final_num}")
        else:
            print(f"  Final Answer = {sign}({final_num}) / ({final_bot_str})")

    print("=" * 66 + "\n")


def explain_algebra_root(expr_str, root_index=2):
    cleaned = expr_str.replace(" ", "")

    # Detect if user entered a fraction like (18x^3)/(25y^2) or 18x^3/25y^2
    if "/" in cleaned:
        parts = cleaned.split("/")
        if len(parts) != 2:
            print("Error: Please enter a single fraction like 18x^3 / 25y^2.")
            return
        num_part = parts[0].strip("()")
        den_part = parts[1].strip("()")
        explain_fraction_algebra_root(num_part, den_part, root_index)
        return

    root_label = get_root_symbol(root_index)
    print("\n" + "=" * 66)
    print(f"MODE 3A: ALGEBRAIC VARIABLE ROOT: {root_label}({expr_str})")
    print("=" * 66)

    if root_index < 2:
        print("Error: Root index must be 2 or higher.")
        return

    try:
        coeff, var_exps = parse_monomial(cleaned)
    except ValueError as e:
        print(f"Error: {e}")
        return

    if coeff < 0 and root_index % 2 == 0:
        print("Error: Cannot simplify an even root of a negative coefficient in real numbers.")
        return

    is_neg = coeff < 0
    abs_coeff = abs(coeff)

    # Step 1: Split terms
    print("\n--- STEP 1: Split the Number and Each Variable ---")
    parts = []
    if abs_coeff != 1 or not var_exps:
        parts.append(f"{root_label}({abs_coeff})")
    for v, e in var_exps.items():
        parts.append(f"{root_label}({format_term(v, e)})")
    print(f"  Rewrite separately:  {' × '.join(parts)}")

    # Step 2: Factor coefficient
    if abs_coeff > 1:
        print(f"\n--- STEP 2: Factor the Number ({abs_coeff}) ---")
        factors, _ = get_prime_division_steps(abs_coeff)
        print(f"  Prime factors: {abs_coeff} = {' × '.join(map(str, factors))}")
    else:
        print("\n--- STEP 2: Coefficient Check ---")
        print("  Coefficient is 1 (no number factoring needed).")

    # Step 3: Divide variable exponents
    if var_exps:
        print(f"\n--- STEP 3: Divide Variable Exponents by {root_index} ---")
        print("  Rule: Quotient goes OUTSIDE the root, Remainder stays INSIDE.")
        for v, e in var_exps.items():
            q, r = e // root_index, e % root_index
            print(f"  • {format_term(v, e)}:  {e} ÷ {root_index} = {q} remainder {r}")
            print(f"    -> Outside: {format_term(v, q) or 'none'}   |   Inside: {format_term(v, r) or 'none'}")

    out_coeff, in_coeff, out_vars, in_vars = simplify_monomial_parts(abs_coeff, var_exps, root_index)
    outside_str = build_monomial_str(out_coeff, out_vars)
    inside_str = build_monomial_str(in_coeff, in_vars, show_one_if_empty=False)

    print("\n--- STEP 4: Write the Final Simplified Expression ---")
    sign = "-" if is_neg else ""
    if not inside_str:
        final_ans = f"{sign}{outside_str}"
    elif outside_str == "1":
        final_ans = f"{sign}{root_label}({inside_str})"
    else:
        final_ans = f"{sign}{outside_str}{root_label}({inside_str})"

    print(f"  Final Answer = {final_ans}")
    if root_index % 2 == 0 and out_vars:
        print("  (Note: Use absolute value bars on odd-powered variables outside if variables can be negative.)")
    print("=" * 66 + "\n")


# ==============================================================================
# MAIN INTERACTIVE MENU
# ==============================================================================
def main():
    while True:
        print("\n" + "*" * 62)
        print("         ALL-IN-ONE MANUAL ROOT CALCULATOR (root.py)")
        print("*" * 62)
        print("1. Whole Numbers     (Prime factorization ladder, nth roots)")
        print("2. Decimal Numbers   (Long-division method + bracket art)")
        print("3. Algebra & Fractions (Variables like 72x^5y^4 or 18x^3/25y^2)")
        print("4. Exit")
        print("*" * 62)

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
            expr = input("Enter expression or fraction (e.g., 72x^5y^4 or 18x^3/25y^2): ").strip()
            idx_input = input("Enter root index (default 2 for square root): ").strip()
            idx = int(idx_input) if idx_input.isdigit() else 2
            explain_algebra_root(expr, idx)

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("\n[!] Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()






