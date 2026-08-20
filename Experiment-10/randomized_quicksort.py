# ============================================================
# EXPERIMENT 10
# IMPROVING QUICK SORT USING RANDOMIZED ALGORITHM
# ============================================================

import random
import time
import sys

sys.setrecursionlimit(20000)

comparisons = 0


# ------------------------------------------------------------
# PARTITION
# ------------------------------------------------------------

def partition(arr, low, high):

    global comparisons

    pivot = arr[high]

    i = low - 1

    for j in range(low, high):

        comparisons += 1

        if arr[j] <= pivot:

            i += 1

            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = (
        arr[high],
        arr[i + 1]
    )

    return i + 1


# ------------------------------------------------------------
# DETERMINISTIC QUICK SORT
# ------------------------------------------------------------

def deterministic_quicksort(arr, low, high):

    if low < high:

        pivot_index = partition(
            arr,
            low,
            high
        )

        deterministic_quicksort(
            arr,
            low,
            pivot_index - 1
        )

        deterministic_quicksort(
            arr,
            pivot_index + 1,
            high
        )


# ------------------------------------------------------------
# RANDOMIZED QUICK SORT
# ------------------------------------------------------------

def randomized_quicksort(arr, low, high):

    if low < high:

        random_index = random.randint(
            low,
            high
        )

        # Move random pivot to end
        arr[random_index], arr[high] = (
            arr[high],
            arr[random_index]
        )

        pivot_index = partition(
            arr,
            low,
            high
        )

        randomized_quicksort(
            arr,
            low,
            pivot_index - 1
        )

        randomized_quicksort(
            arr,
            pivot_index + 1,
            high
        )


# ------------------------------------------------------------
# TEST FUNCTION
# ------------------------------------------------------------

def run_test(sort_function, arr):

    global comparisons

    test_array = arr[:]

    comparisons = 0

    start = time.perf_counter()

    sort_function(
        test_array,
        0,
        len(test_array) - 1
    )

    elapsed = (
        time.perf_counter() - start
    ) * 1000

    return comparisons, elapsed


# ------------------------------------------------------------
# DATASET GENERATION
# ------------------------------------------------------------

N = 5000

test_cases = {

    "Random":
        [random.randint(1, 100000)
         for _ in range(N)],

    "Sorted":
        list(range(N)),

    "Reverse":
        list(range(N, 0, -1)),

    "Nearly Sorted":
        list(range(N))
}


# Slightly shuffle nearly sorted array

for _ in range(N // 20):

    i = random.randint(0, N - 1)
    j = random.randint(0, N - 1)

    test_cases["Nearly Sorted"][i], \
    test_cases["Nearly Sorted"][j] = \
        test_cases["Nearly Sorted"][j], \
        test_cases["Nearly Sorted"][i]


# ------------------------------------------------------------
# MAIN OUTPUT
# ------------------------------------------------------------

print("\n" + "=" * 82)
print("           QUICK SORT vs RANDOMIZED QUICK SORT")
print("=" * 82)

print(f"\nDataset Size : {N}")

print("\n" + "-" * 82)

print(
    f"{'Input Type':<18}"
    f"{'DQS Comps':>14}"
    f"{'DQS Time':>14}"
    f"{'RQS Comps':>14}"
    f"{'RQS Time':>14}"
    f"{'Winner':>12}"
)

print("-" * 82)


for case, arr in test_cases.items():

    d_comps, d_time = run_test(
        deterministic_quicksort,
        arr
    )

    r_comps, r_time = run_test(
        randomized_quicksort,
        arr
    )

    # Determine winner based on comparisons
    if r_comps < d_comps:
        winner = "RQS"

    elif d_comps < r_comps:
        winner = "DQS"

    else:
        winner = "TIE"

    print(
        f"{case:<18}"
        f"{d_comps:>14}"
        f"{d_time:>13.2f} ms"
        f"{r_comps:>14}"
        f"{r_time:>13.2f} ms"
        f"{winner:>12}"
    )


print("\n" + "=" * 82)

print("                    ANALYSIS")
print("=" * 82)

print("""
Deterministic Quick Sort:
    Worst Case  -> O(n^2)
    Average     -> O(n log n)

Randomized Quick Sort:
    Expected    -> O(n log n)

The randomized pivot selection reduces the
chance of repeatedly choosing the smallest
or largest element as the pivot.
""")

print("=" * 82)
print("RANDOMIZED QUICK SORT ANALYSIS COMPLETED")
print("=" * 82)