# ============================================================
# EXPERIMENT 7
# N-QUEENS USING BACKTRACKING
# ============================================================

def is_safe(board, row, col):

    for previous_row in range(row):

        placed_col = board[previous_row]

        # Same column
        if placed_col == col:
            return False

        # Same diagonal
        if abs(previous_row - row) == abs(placed_col - col):
            return False

    return True


def solve_n_queens(n):

    board = [-1] * n
    solutions = []
    backtracks = [0]

    def backtrack(row):

        if row == n:
            solutions.append(board[:])
            return

        for col in range(n):

            if is_safe(board, row, col):

                board[row] = col

                backtrack(row + 1)

                # Undo choice
                board[row] = -1
                backtracks[0] += 1

    backtrack(0)

    return solutions, backtracks[0]


def display_board(solution, n):

    print("\n      " + "   ".join(str(i + 1) for i in range(n)))
    print("    " + "+---" * n + "+")

    for row in range(n):

        print(f"{row + 1:>2}  |", end="")

        for col in range(n):

            if solution[row] == col:
                print(" Q |", end="")
            else:
                print(" . |", end="")

        print()
        print("    " + "+---" * n + "+")


# ------------------------------------------------------------
# MAIN PROGRAM
# ------------------------------------------------------------

print("\n" + "=" * 58)
print("             N-QUEENS - BACKTRACKING")
print("=" * 58)

for n in [4, 6, 8]:

    solutions, backtracks = solve_n_queens(n)

    print(f"\n+---------------- N = {n} ----------------+")

    print(f"  Valid Solutions : {len(solutions)}")
    print(f"  Backtracks      : {backtracks}")

    if n == 4:

        print("\n  >>> DISPLAYING ALL 4-QUEENS SOLUTIONS <<<")

        for number, solution in enumerate(solutions, 1):

            print(f"\n  Solution {number} : {solution}")

            display_board(solution, n)

print("\n" + "=" * 58)
print("BACKTRACKING SEARCH COMPLETED SUCCESSFULLY")
print("=" * 58)

print("\nObservation:")
print("  N=4  ->  2 solutions")
print("  N=6  ->  4 solutions")
print("  N=8  ->  92 solutions")

print("\n>> Invalid configurations are rejected early.")
print(">> Backtracking prunes a huge portion of the search space.")