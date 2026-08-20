# ============================================================
# EXPERIMENT 8
# TRAVELLING SALESMAN PROBLEM - BRANCH AND BOUND
# ============================================================

import heapq

INF = float('inf')


def reduce_matrix(matrix):

    matrix = [row[:] for row in matrix]

    n = len(matrix)
    reduction_cost = 0

    # --------------------------------------------------------
    # Row Reduction
    # --------------------------------------------------------

    for i in range(n):

        minimum = min(matrix[i])

        if minimum != INF and minimum > 0:

            reduction_cost += minimum

            for j in range(n):

                if matrix[i][j] != INF:
                    matrix[i][j] -= minimum

    # --------------------------------------------------------
    # Column Reduction
    # --------------------------------------------------------

    for j in range(n):

        minimum = min(matrix[i][j] for i in range(n))

        if minimum != INF and minimum > 0:

            reduction_cost += minimum

            for i in range(n):

                if matrix[i][j] != INF:
                    matrix[i][j] -= minimum

    return matrix, reduction_cost


def branch_and_bound_tsp(cost):

    n = len(cost)

    reduced_matrix, initial_bound = reduce_matrix(cost)

    # Priority queue:
    # (bound, current_cost, path, matrix)

    pq = []

    heapq.heappush(
        pq,
        (initial_bound, 0, [0], reduced_matrix)
    )

    best_cost = INF
    best_path = None

    states_explored = 0
    states_pruned = 0

    while pq:

        bound, current_cost, path, matrix = heapq.heappop(pq)

        states_explored += 1

        # Pruning
        if bound >= best_cost:
            states_pruned += 1
            continue

        current_city = path[-1]

        # ----------------------------------------------------
        # All cities visited
        # ----------------------------------------------------

        if len(path) == n:

            return_cost = cost[current_city][0]

            if return_cost != INF:

                total_cost = current_cost + return_cost

                if total_cost < best_cost:

                    best_cost = total_cost
                    best_path = path + [0]

            continue

        # ----------------------------------------------------
        # Explore unvisited cities
        # ----------------------------------------------------

        for next_city in range(n):

            if next_city in path:
                continue

            if cost[current_city][next_city] == INF:
                continue

            new_cost = (
                current_cost
                + cost[current_city][next_city]
            )

            new_matrix = [row[:] for row in matrix]

            # Block current city row
            for j in range(n):
                new_matrix[current_city][j] = INF

            # Block next city column
            for i in range(n):
                new_matrix[i][next_city] = INF

            # Prevent immediate return to source
            new_matrix[next_city][0] = INF

            new_matrix, reduction = reduce_matrix(new_matrix)

            new_bound = new_cost + reduction

            if new_bound < best_cost:

                heapq.heappush(
                    pq,
                    (
                        new_bound,
                        new_cost,
                        path + [next_city],
                        new_matrix
                    )
                )

            else:
                states_pruned += 1

    return best_path, best_cost, states_explored, states_pruned


# ------------------------------------------------------------
# COST MATRIX
# ------------------------------------------------------------

cost = [
    [INF, 10, 8, 9, 7],
    [10, INF, 10, 5, 6],
    [8, 10, INF, 8, 9],
    [9, 5, 8, INF, 6],
    [7, 6, 9, 6, INF]
]

cities = ["A", "B", "C", "D", "E"]

print("\n" + "=" * 65)
print("       TRAVELLING SALESMAN - BRANCH & BOUND")
print("=" * 65)

print("\n[ COST MATRIX ]")

print("      " + " ".join(f"{city:>6}" for city in cities))

for i in range(len(cost)):

    print(
        f"{cities[i]:>3} |",
        end=""
    )

    for value in cost[i]:

        if value == INF:
            print(f"{'INF':>6}", end="")
        else:
            print(f"{value:>6}", end="")

    print()

best_path, best_cost, explored, pruned = branch_and_bound_tsp(cost)

print("\n" + "-" * 65)

tour = " -> ".join(cities[i] for i in best_path)

print(f"Optimal Tour       : {tour}")
print(f"Minimum Cost       : {best_cost}")

print("\n[ PATH VERIFICATION ]")

for i in range(len(best_path) - 1):

    u = best_path[i]
    v = best_path[i + 1]

    print(
        f"  {cities[u]} -> {cities[v]} "
        f": cost = {cost[u][v]}"
    )

print("\n[ SEARCH STATISTICS ]")

print(f"  States Explored : {explored}")
print(f"  States Pruned   : {pruned}")

print("\n" + "=" * 65)
print("OPTIMAL ROUTE FOUND - BRANCH & BOUND SUCCESS")
print("=" * 65)