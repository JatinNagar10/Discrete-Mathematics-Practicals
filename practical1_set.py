# ============================================================
# Practical 1: SET Class with Set Operations
# ============================================================

class SET:
    def __init__(self, elements=None):
        if elements is None:
            self.elements = []
        else:
            # Remove duplicates while preserving order
            self.elements = list(dict.fromkeys(elements))

    def __repr__(self):
        return "{" + ", ".join(str(e) for e in self.elements) + "}"

    def __len__(self):
        return len(self.elements)

    # a. Check if element is a member of the set
    def is_member(self, element):
        return element in self.elements

    # b. Power Set - list all subsets
    def powerset(self):
        result = [[]]
        for elem in self.elements:
            result += [subset + [elem] for subset in result]
        power = [SET(s) for s in result]
        return power

    # c. Subset - check if self is a subset of other
    def subset(self, other):
        for elem in self.elements:
            if not other.is_member(elem):
                return False
        return True

    # d. Union and Intersection
    def union(self, other):
        combined = self.elements + [e for e in other.elements if e not in self.elements]
        return SET(combined)

    def intersection(self, other):
        common = [e for e in self.elements if other.is_member(e)]
        return SET(common)

    # e. Complement (Universal Set provided by user)
    def complement(self, universal):
        comp = [e for e in universal.elements if not self.is_member(e)]
        return SET(comp)

    # f. Set Difference and Symmetric Difference
    def difference(self, other):
        diff = [e for e in self.elements if not other.is_member(e)]
        return SET(diff)

    def symmetric_difference(self, other):
        diff1 = self.difference(other)
        diff2 = other.difference(self)
        return diff1.union(diff2)

    # g. Cartesian Product
    def cartesian_product(self, other):
        product = [(a, b) for a in self.elements for b in other.elements]
        return product


def run_practical1():
    print("\n" + "="*60)
    print("        PRACTICAL 1: SET OPERATIONS")
    print("="*60)

    while True:
        print("\n--- SET OPERATIONS MENU ---")
        print("1.  is_member   - Check if element belongs to set")
        print("2.  powerset    - List all elements of power set")
        print("3.  subset      - Check if one set is subset of other")
        print("4.  union       - Union of two sets")
        print("5.  intersection- Intersection of two sets")
        print("6.  complement  - Complement of a set")
        print("7.  difference  - Set difference (A - B)")
        print("8.  sym_diff    - Symmetric difference")
        print("9.  cartesian   - Cartesian product")
        print("0.  Back to Main Menu")
        print("-"*40)

        choice = input("Enter choice: ").strip()

        if choice == '0':
            break

        elif choice == '1':
            elems = input("Enter set elements (space-separated): ").split()
            s = SET(elems)
            elem = input("Enter element to check: ")
            print(f"Is '{elem}' a member of {s}? -> {s.is_member(elem)}")

        elif choice == '2':
            elems = input("Enter set elements (space-separated): ").split()
            s = SET(elems)
            ps = s.powerset()
            print(f"Power set of {s} (Total {len(ps)} subsets):")
            for i, subset in enumerate(ps):
                print(f"  {i+1}. {subset}")

        elif choice == '3':
            elems_a = input("Enter elements of Set A (space-separated): ").split()
            elems_b = input("Enter elements of Set B (space-separated): ").split()
            A = SET(elems_a)
            B = SET(elems_b)
            print(f"A = {A}")
            print(f"B = {B}")
            print(f"Is A a subset of B? -> {A.subset(B)}")
            print(f"Is B a subset of A? -> {B.subset(A)}")

        elif choice == '4':
            elems_a = input("Enter elements of Set A (space-separated): ").split()
            elems_b = input("Enter elements of Set B (space-separated): ").split()
            A, B = SET(elems_a), SET(elems_b)
            print(f"A = {A}, B = {B}")
            print(f"A ∪ B = {A.union(B)}")

        elif choice == '5':
            elems_a = input("Enter elements of Set A (space-separated): ").split()
            elems_b = input("Enter elements of Set B (space-separated): ").split()
            A, B = SET(elems_a), SET(elems_b)
            print(f"A = {A}, B = {B}")
            print(f"A ∩ B = {A.intersection(B)}")

        elif choice == '6':
            elems_u = input("Enter elements of Universal Set (space-separated): ").split()
            elems_a = input("Enter elements of Set A (space-separated): ").split()
            U = SET(elems_u)
            A = SET(elems_a)
            print(f"U = {U}, A = {A}")
            print(f"A' (complement) = {A.complement(U)}")

        elif choice == '7':
            elems_a = input("Enter elements of Set A (space-separated): ").split()
            elems_b = input("Enter elements of Set B (space-separated): ").split()
            A, B = SET(elems_a), SET(elems_b)
            print(f"A = {A}, B = {B}")
            print(f"A - B = {A.difference(B)}")
            print(f"B - A = {B.difference(A)}")

        elif choice == '8':
            elems_a = input("Enter elements of Set A (space-separated): ").split()
            elems_b = input("Enter elements of Set B (space-separated): ").split()
            A, B = SET(elems_a), SET(elems_b)
            print(f"A = {A}, B = {B}")
            print(f"A △ B = {A.symmetric_difference(B)}")

        elif choice == '9':
            elems_a = input("Enter elements of Set A (space-separated): ").split()
            elems_b = input("Enter elements of Set B (space-separated): ").split()
            A, B = SET(elems_a), SET(elems_b)
            print(f"A = {A}, B = {B}")
            cp = A.cartesian_product(B)
            print(f"A × B = {{ {', '.join(str(p) for p in cp)} }}")

        else:
            print("Invalid choice. Try again.")
