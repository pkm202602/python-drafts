
"""

Design a clean folder layout (with a master main.py launcher that imports manual_root_solver alongside future scripts)

I would organize the project using a package-based solvers/ directory paired with a single root-level main.py launcher. This keeps your root folder clean, lets every solver stay runnable both standalone and from the master menu, and makes adding future math modules as simple as dropping in one file.

Recommended Folder Layout

"""
"""
```text
stepwise-math/
├── main.py                      # Master CLI launcher (single entry point)
├── README.md                    # Project overview & usage guide
├── solvers/                     # Package containing all step-by-step modules
│   ├── __init__.py              # Marks 'solvers' as a Python package
│   ├── manual_root_solver.py    # Your existing root calculator (Mode 1 & 2)
│   ├── manual_long_division.py  # (Future) Classic integer/decimal long division
│   ├── manual_gcf_lcm.py        # (Future) Shared prime-ladder GCF & LCM
│   └── manual_quadratic.py      # (Future) Step-by-step quadratic formula solver
└── utils/                       # Shared formatting helpers (optional)
    ├── __init__.py
    └── cli_helpers.py           # Reusable banners, input prompts, and ASCII borders
```
"""
"""

How Each Piece Fits Together

• main.py (Master Launcher): Displays a top-level topic menu (Roots, Long Division, GCF/LCM, etc.) and calls manual_root_solver.main() when selected. When a user exits a sub-menu, control returns smoothly to main.py.
• solvers/manual_root_solver.py: Works untouched inside solvers/. Because it has if __name__ == "__main__": main() at the bottom, you can still run python solvers/manual_root_solver.py directly or launch it through python main.py.
• utils/cli_helpers.py: Prevents code duplication once you build a second or third script—you can store your === header printers and validated int/Decimal input prompts in one place.

Starter Code for main.py

Here is how your master launcher connects to manual_root_solver.py and leaves clean slots for future modules:
"""
from solvers import manual_root_solver

# Future imports:
# from solvers import manual_long_division
# from solvers import manual_gcf_lcm


def main():
    while True:
        print("\n" + "=" * 64)
        print("           STEPWISE MATH — INTERACTIVE STUDY SUITE")
        print("=" * 64)
        print("1. Roots & Radicals (Prime Factorization & Decimal Long-Division)")
        print("2. Long Division (Coming Soon)")
        print("3. GCF & LCM Ladder (Coming Soon)")
        print("4. Exit")
        print("=" * 64)

        choice = input("Select a math module (1-4): ").strip()

        if choice == "1":
            # Launches your existing root solver menu; returns here on Option 3 (Exit)
            manual_root_solver.main()
        elif choice == "2":
            print("\n[i] Long Division module is not installed yet.")
        elif choice == "3":
            print("\n[i] GCF & LCM module is not installed yet.")
        elif choice == "4":
            print("Exiting Stepwise Math. Goodbye!")
            break
        else:
            print("\n[!] Invalid choice. Please enter a number from 1 to 4.")


if __name__ == "__main__":
    main()

"""
Would you like me to:
Generate a downloadable main.py file ready to drop into your project folder
Build one of the next modules (such as manual_gcf_lcm.py reusing your prime division ladder)
"""
"""

Build one of the next modules (such as manual_gcf_lcm.py reusing your prime division ladder)

Here is your file: manual_gcf_lcm.py
"""
