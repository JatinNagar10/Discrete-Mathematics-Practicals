# ============================================================
# Practical 7: In-degree and Out-degree of Directed Graph
# ============================================================

def compute_degrees(adj_matrix, n):
    in_degree  = [0] * n
    out_degree = [0] * n
    for i in range(n):
        for j in range(n):
            if adj_matrix[i][j] == 1:
                out_degree[i] += 1
                in_degree[j]  += 1
    return in_degree, out_degree

def display_adj_matrix(matrix, n):
    print("\nAdjacency Matrix:")
    header = "    " + "  ".join(str(i+1) for i in range(n))
    print(header)
    print("   " + "-" * (3 * n))
    for i in range(n):
        row = f"{i+1} | " + "  ".join(str(matrix[i][j]) for j in range(n))
        print(row)

def run_practical7():
    print("\n" + "="*60)
    print("   PRACTICAL 7: IN-DEGREE AND OUT-DEGREE (DIRECTED GRAPH)")
    print("="*60)

    while True:
        print("\n--- DIRECTED GRAPH MENU ---")
        print("1. Compute in-degree and out-degree")
        print("0. Back to Main Menu")
        choice = input("Enter choice: ").strip()

        if choice == '0':
            break
        elif choice == '1':
            try:
                n = int(input("Enter number of vertices: "))
                print(f"\nEnter the {n}x{n} adjacency matrix (directed graph).")
                print("(matrix[i][j]=1 means directed edge from vertex i+1 to vertex j+1)")
                matrix = []
                for i in range(n):
                    while True:
                        row_input = input(f"  Row {i+1}: ").split()
                        if len(row_input) == n and all(x in ('0','1') for x in row_input):
                            matrix.append([int(x) for x in row_input])
                            break
                        print(f"  Invalid. Enter exactly {n} values (0 or 1).")

                display_adj_matrix(matrix, n)

                in_deg, out_deg = compute_degrees(matrix, n)

                print(f"\n{'Vertex':<10} {'In-Degree':<15} {'Out-Degree':<15}")
                print("-" * 40)
                for i in range(n):
                    print(f"  {i+1:<8} {in_deg[i]:<15} {out_deg[i]:<15}")

                print(f"\nSum of In-degrees : {sum(in_deg)}")
                print(f"Sum of Out-degrees: {sum(out_deg)}")
                print("(Both sums equal total number of directed edges)")

            except ValueError:
                print("Invalid input.")
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    run_practical7()
