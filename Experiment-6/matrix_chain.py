# ============================================================
# EXPERIMENT 6
# MATRIX CHAIN MULTIPLICATION USING DYNAMIC PROGRAMMING
# ============================================================

def matrix_chain_order(dims):
    n = len(dims) - 1

    # m[i][j] = minimum multiplication cost
    m = [[0] * (n + 1) for _ in range(n + 1)]

    # s[i][j] = optimal split point
    s = [[0] * (n + 1) for _ in range(n + 1)]

    # Chain length
    for length in range(2, n + 1):

        for i in range(1, n - length + 2):

            j = i + length - 1
            m[i][j] = float('inf')

            for k in range(i, j):

                cost = (
                    m[i][k]
                    + m[k + 1][j]
                    + dims[i - 1] * dims[k] * dims[j]
                )

                if cost < m[i][j]:
                    m[i][j] = cost
                    s[i][j] = k

    return m, s


def optimal_parenthesization(s, i, j):

    if i == j:
        return f"A{i}"

    k = s[i][j]

    left = optimal_parenthesization(s, i, k)
    right = optimal_parenthesization(s, k + 1, j)

    return f"({left} x {right})"


def display_dp_table(m, n):

    print("\n+------------------------------------------------+")
    print("|              DP COST TABLE                    |")
    print("+------------------------------------------------+")

    print("       ", end="")

    for j in range(1, n + 1):
        print(f"A{j:^8}", end="")

    print()

    print("       " + "-" * (n * 11))

    for i in range(1, n + 1):

        print(f"A{i:<5}", end="")

        for j in range(1, n + 1):

            if j < i:
                print(f"{'---':^11}", end="")
            else:
                print(f"{m[i][j]:^11}", end="")

        print()


# ------------------------------------------------------------
# MAIN PROGRAM
# ------------------------------------------------------------

dims = [10, 30, 5, 60, 10]

n = len(dims) - 1

print("\n" + "=" * 62)
print("        MATRIX CHAIN MULTIPLICATION - DP")
print("=" * 62)

print("\n[ MATRIX DIMENSIONS ]")

for i in range(n):
    print(f"  A{i + 1} : {dims[i]} x {dims[i + 1]}")

m, s = matrix_chain_order(dims)

minimum_cost = m[1][n]

order = optimal_parenthesization(s, 1, n)

print("\n" + "-" * 62)

print(f"Minimum Scalar Multiplications : {minimum_cost}")
print(f"Optimal Parenthesization       : {order}")

display_dp_table(m, n)

print("\n" + "=" * 62)
print("STATUS : OPTIMAL ORDER FOUND")
print("=" * 62)

print(f"\n>> DP successfully reduced the multiplication cost to {minimum_cost}.")
print(">> Dynamic Programming avoids recomputing overlapping subproblems.")