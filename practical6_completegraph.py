# ============================================================
# Practical 6: Check if Graph is Complete
# ============================================================

def is_complete_graph(adj_matrix):
    """
    A graph is complete (Kn) if every pair of distinct vertices
    is connected by a unique edge. No self-loops in a simple complete graph.
    """
    n = len(adj_matrix)
    for i in range(n):
        for j in range(n):
            if i == j:
                if adj_matrix[i][j] != 0:
                    return False, "Self-loops present (not a simple graph)"
            else:
                if adj_matrix[i][j] != 1:
                    return False, f"Missing edge between vertex {i+1} and vertex {j+1}"
    return True, f"Graph is Complete (K{n})"

def display_adj_matrix(matrix, n):
    print("\nAdjacency Matrix:")
    header = "    " + "  ".join(str(i+1) for i in range(n))
    print(header)
    print("   " + "-" * (3 * n))
    for i in range(n):
        row = f"{i+1} | " + "  ".join(str(matrix[i][j]) for j in range(n))
        print(row)

def run_practical6():
    print("\n" + "="*60)
    print("   PRACTICAL 6: CHECK IF GRAPH IS COMPLETE")
    print("="*60)

    while True:
        print("\n--- COMPLETE GRAPH MENU ---")
        print("1. Check if graph is complete")
        print("0. Back to Main Menu")
        choice = input("Enter choice: ").strip()

        if choice == '0':
            break
        elif choice == '1':
            try:
                n = int(input("Enter number of vertices: "))
                print(f"\nEnter the {n}x{n} adjacency matrix row by row.")
                print("(0 = no edge, 1 = edge; space-separated)")
                matrix = []
                for i in range(n):
                    while True:
                        row_input = input(f"  Row {i+1}: ").split()
                        if len(row_input) == n and all(x in ('0','1') for x in row_input):
                            matrix.append([int(x) for x in row_input])
                            break
                        print(f"  Invalid. Enter exactly {n} values (0 or 1).")

                display_adj_matrix(matrix, n)

                result, message = is_complete_graph(matrix)
                print(f"\nResult: {message}")

                # Count edges
                edges = sum(matrix[i][j] for i in range(n) for j in range(i+1, n))
                expected = n * (n - 1) // 2
                print(f"Edges present: {edges} | Expected for K{n}: {expected}")

            except ValueError:
                print("Invalid input.")
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    run_practical6()
