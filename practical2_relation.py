# ============================================================
# Practical 2: RELATION Class using Matrix Representation
# ============================================================

class RELATION:
    def __init__(self, matrix, elements=None):
        self.matrix = matrix
        self.n = len(matrix)
        self.elements = elements if elements else list(range(1, self.n + 1))

    def display(self):
        print("\nRelation Matrix:")
        header = "    " + "  ".join(str(e) for e in self.elements)
        print(header)
        print("   " + "-" * (3 * self.n))
        for i in range(self.n):
            row = f"{self.elements[i]} | " + "  ".join(str(self.matrix[i][j]) for j in range(self.n))
            print(row)

    def display_pairs(self):
        pairs = []
        for i in range(self.n):
            for j in range(self.n):
                if self.matrix[i][j] == 1:
                    pairs.append(f"({self.elements[i]}, {self.elements[j]})")
        print("Relation pairs: {" + ", ".join(pairs) + "}")

    # Reflexive: (a,a) in R for all a
    def is_reflexive(self):
        for i in range(self.n):
            if self.matrix[i][i] != 1:
                return False
        return True

    # Symmetric: (a,b) in R => (b,a) in R
    def is_symmetric(self):
        for i in range(self.n):
            for j in range(self.n):
                if self.matrix[i][j] == 1 and self.matrix[j][i] != 1:
                    return False
        return True

    # Anti-symmetric: (a,b) in R and (b,a) in R => a == b
    def is_antisymmetric(self):
        for i in range(self.n):
            for j in range(self.n):
                if i != j and self.matrix[i][j] == 1 and self.matrix[j][i] == 1:
                    return False
        return True

    # Transitive: (a,b) in R and (b,c) in R => (a,c) in R
    def is_transitive(self):
        for i in range(self.n):
            for j in range(self.n):
                if self.matrix[i][j] == 1:
                    for k in range(self.n):
                        if self.matrix[j][k] == 1 and self.matrix[i][k] != 1:
                            return False
        return True

    def classify(self):
        reflexive     = self.is_reflexive()
        symmetric     = self.is_symmetric()
        antisymmetric = self.is_antisymmetric()
        transitive    = self.is_transitive()

        print("\n--- Relation Properties ---")
        print(f"  Reflexive     : {reflexive}")
        print(f"  Symmetric     : {symmetric}")
        print(f"  Anti-symmetric: {antisymmetric}")
        print(f"  Transitive    : {transitive}")

        print("\n--- Classification ---")
        if reflexive and symmetric and transitive:
            print("  => EQUIVALENCE RELATION")
        elif reflexive and antisymmetric and transitive:
            print("  => PARTIAL ORDER RELATION (POSET)")
        else:
            print("  => NEITHER Equivalence NOR Partial Order")


def run_practical2():
    print("\n" + "="*60)
    print("        PRACTICAL 2: RELATION PROPERTIES")
    print("="*60)

    while True:
        print("\n--- RELATION MENU ---")
        print("1. Enter and analyse a relation")
        print("0. Back to Main Menu")
        choice = input("Enter choice: ").strip()

        if choice == '0':
            break

        elif choice == '1':
            try:
                n = int(input("Enter number of elements in the set: "))
                elems_input = input(f"Enter {n} elements (space-separated): ").split()
                if len(elems_input) != n:
                    print(f"Please enter exactly {n} elements.")
                    continue

                print(f"\nEnter the {n}x{n} relation matrix row by row.")
                print("(Enter 0 or 1, space-separated per row)")
                matrix = []
                for i in range(n):
                    while True:
                        row_input = input(f"  Row {i+1} ({elems_input[i]}): ").split()
                        if len(row_input) == n and all(x in ('0','1') for x in row_input):
                            matrix.append([int(x) for x in row_input])
                            break
                        print(f"  Invalid. Enter exactly {n} values (0 or 1).")

                rel = RELATION(matrix, elems_input)
                rel.display()
                rel.display_pairs()
                rel.classify()

            except ValueError:
                print("Invalid input. Please enter integers.")
        else:
            print("Invalid choice.")
