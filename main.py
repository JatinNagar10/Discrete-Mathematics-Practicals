#!/usr/bin/env python3
# ============================================================
#       DISCRETE MATHEMATICS - PRACTICAL PROGRAMS
#       All 7 Practicals - Menu Driven Program
# ============================================================

from practical1_set          import run_practical1
from practical2_relation     import run_practical2
from practical3_permutations import run_practical3
from practical4_equation     import run_practical4
from practical5_polynomial   import run_practical5
from practical6_completegraph import run_practical6
from practical7_degrees      import run_practical7

def main_menu():
    while True:
        print("\n" + "="*60)
        print("    DISCRETE MATHEMATICS - PRACTICAL PROGRAMS")
        print("="*60)
        print("  1. Practical 1  - SET Operations")
        print("  2. Practical 2  - RELATION Properties")
        print("  3. Practical 3  - Permutations")
        print("  4. Practical 4  - Solutions of x1+x2+...+xn = C")
        print("  5. Practical 5  - Polynomial Evaluation")
        print("  6. Practical 6  - Complete Graph Check")
        print("  7. Practical 7  - In/Out Degree of Directed Graph")
        print("  0. Exit")
        print("="*60)

        choice = input("Select Practical (0-7): ").strip()

        if   choice == '1': run_practical1()
        elif choice == '2': run_practical2()
        elif choice == '3': run_practical3()
        elif choice == '4': run_practical4()
        elif choice == '5': run_practical5()
        elif choice == '6': run_practical6()
        elif choice == '7': run_practical7()
        elif choice == '0':
            print("\nExiting. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 0-7.")

if __name__ == "__main__":
    main_menu()
