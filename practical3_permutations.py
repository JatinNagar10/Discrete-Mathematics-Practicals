# ============================================================
# Practical 3: Permutations of a Set of Digits
# ============================================================

def permutations_without_repetition(digits, r=None):
    """Generate all permutations without repetition."""
    if r is None:
        r = len(digits)
    result = []
    def backtrack(current, remaining):
        if len(current) == r:
            result.append(current[:])
            return
        for i, d in enumerate(remaining):
            current.append(d)
            backtrack(current, remaining[:i] + remaining[i+1:])
            current.pop()
    backtrack([], digits)
    return result

def permutations_with_repetition(digits, r):
    """Generate all permutations with repetition."""
    result = []
    def backtrack(current):
        if len(current) == r:
            result.append(current[:])
            return
        for d in digits:
            current.append(d)
            backtrack(current)
            current.pop()
    backtrack([])
    return result

def run_practical3():
    print("\n" + "="*60)
    print("        PRACTICAL 3: PERMUTATIONS")
    print("="*60)

    while True:
        print("\n--- PERMUTATION MENU ---")
        print("1. Permutations WITHOUT repetition")
        print("2. Permutations WITH repetition")
        print("0. Back to Main Menu")
        choice = input("Enter choice: ").strip()

        if choice == '0':
            break

        elif choice in ('1', '2'):
            digits = input("Enter the set of digits/elements (space-separated): ").split()
            if not digits:
                print("No elements entered.")
                continue

            if choice == '1':
                r_input = input(f"Enter length r (1 to {len(digits)}, press Enter for full permutation): ").strip()
                r = int(r_input) if r_input else len(digits)
                if r < 1 or r > len(digits):
                    print("Invalid r.")
                    continue
                perms = permutations_without_repetition(digits, r)
                print(f"\nP({len(digits)},{r}) = {len(perms)} permutations (without repetition):")
            else:
                r = int(input("Enter length r: ").strip())
                perms = permutations_with_repetition(digits, r)
                print(f"\n{len(digits)}^{r} = {len(perms)} permutations (with repetition):")

            for i, p in enumerate(perms, 1):
                print(f"  {i:4}. {''.join(p)}")
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    run_practical3()
