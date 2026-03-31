# ============================================================
# Practical 5: Polynomial Function Evaluation
# ============================================================

def evaluate_polynomial(coefficients, x):
    """
    Evaluate polynomial given coefficients list.
    coefficients[i] is the coefficient of x^i (ascending order of degree).
    e.g., f(x) = 4x^2 + 2x + 9  => coefficients = [9, 2, 4]
    Uses Horner's method for efficiency.
    """
    n = len(coefficients) - 1  # degree
    result = coefficients[n]
    for i in range(n - 1, -1, -1):
        result = result * x + coefficients[i]
    return result

def display_polynomial(coefficients):
    """Display polynomial in readable form."""
    terms = []
    n = len(coefficients) - 1
    for i in range(n, -1, -1):
        coef = coefficients[i]
        if coef == 0:
            continue
        if i == 0:
            terms.append(str(coef))
        elif i == 1:
            terms.append(f"{coef}x")
        else:
            terms.append(f"{coef}x^{i}")
    return " + ".join(terms) if terms else "0"

def run_practical5():
    print("\n" + "="*60)
    print("        PRACTICAL 5: POLYNOMIAL EVALUATION")
    print("="*60)

    while True:
        print("\n--- POLYNOMIAL MENU ---")
        print("1. Enter polynomial and evaluate")
        print("0. Back to Main Menu")
        choice = input("Enter choice: ").strip()

        if choice == '0':
            break
        elif choice == '1':
            try:
                degree = int(input("Enter the degree of polynomial: "))
                print(f"Enter coefficients from LOWEST to HIGHEST degree")
                print(f"(e.g., for 4x^2 + 2x + 9, enter: 9 2 4)")
                coefs_input = input("Coefficients: ").split()
                if len(coefs_input) != degree + 1:
                    print(f"Need exactly {degree+1} coefficients.")
                    continue
                coefficients = [float(c) for c in coefs_input]
                poly_str = display_polynomial(coefficients)
                print(f"\nPolynomial: f(x) = {poly_str}")

                while True:
                    val = input("\nEnter value of x to evaluate (or 'q' to stop): ").strip()
                    if val.lower() == 'q':
                        break
                    x = float(val)
                    result = evaluate_polynomial(coefficients, x)
                    print(f"f({x}) = {result}")
            except ValueError:
                print("Invalid input.")
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    run_practical5()
