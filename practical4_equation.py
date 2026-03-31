# ============================================================
# Practical 4: Solutions of x1 + x2 + ... + xn = C
# ============================================================

def find_solutions(n, C):
    """Find all non-negative integer solutions to x1+x2+...+xn = C using brute force."""
    solutions = []
    def brute(current, remaining_sum, remaining_vars):
        if remaining_vars == 1:
            solutions.append(current + [remaining_sum])
            return
        for val in range(remaining_sum + 1):
            brute(current + [val], remaining_sum - val, remaining_vars - 1)
    brute([], C, n)
    return solutions

def run_practical4():
    print("\n" + "="*60)
    print("  PRACTICAL 4: SOLUTIONS OF x1 + x2 + ... + xn = C")
    print("="*60)

    while True:
        print("\n--- EQUATION SOLVER MENU ---")
        print("1. Find all solutions")
        print("0. Back to Main Menu")
        choice = input("Enter choice: ").strip()

        if choice == '0':
            break
        elif choice == '1':
            try:
                n = int(input("Enter number of variables (n): "))
                C = int(input("Enter constant C (C <= 10): "))
                if C > 10:
                    print("C must be <= 10.")
                    continue
                if n < 1:
                    print("n must be >= 1.")
                    continue

                solutions = find_solutions(n, C)
                vars_str = " + ".join([f"x{i+1}" for i in range(n)])
                print(f"\nAll non-negative integer solutions of {vars_str} = {C}:")
                print(f"Total solutions: {len(solutions)}\n")
                for i, sol in enumerate(solutions, 1):
                    assignment = ", ".join([f"x{j+1}={sol[j]}" for j in range(n)])
                    print(f"  {i:4}. ({assignment})")
            except ValueError:
                print("Invalid input.")
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    run_practical4()
