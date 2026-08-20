# ============================================================
# EXPERIMENT 9
# BIN PACKING USING APPROXIMATION ALGORITHMS
# ============================================================

def first_fit(items, capacity=1.0):

    bins = []
    contents = []

    for item in items:

        placed = False

        for i in range(len(bins)):

            if bins[i] + item <= capacity:

                bins[i] += item
                contents[i].append(item)

                placed = True
                break

        if not placed:

            bins.append(item)
            contents.append([item])

    return contents


def first_fit_decreasing(items, capacity=1.0):

    sorted_items = sorted(items, reverse=True)

    return first_fit(sorted_items, capacity)


def best_fit_decreasing(items, capacity=1.0):

    sorted_items = sorted(items, reverse=True)

    bins = []
    contents = []

    for item in sorted_items:

        best_index = -1
        smallest_remaining = float('inf')

        for i in range(len(bins)):

            remaining = capacity - bins[i]

            if item <= remaining:

                after_placing = remaining - item

                if after_placing < smallest_remaining:

                    smallest_remaining = after_placing
                    best_index = i

        if best_index != -1:

            bins[best_index] += item
            contents[best_index].append(item)

        else:

            bins.append(item)
            contents.append([item])

    return contents


def display_bins(title, bins, capacity=1.0):

    print(f"\n+--- {title} : {len(bins)} BINS ---+")

    for i, items in enumerate(bins, 1):

        used = sum(items)

        percentage = (used / capacity) * 100

        filled = int(percentage / 5)

        bar = "#" * filled
        empty = "-" * (20 - filled)

        print(
            f"\nBin {i:02d} | "
            f"Items: {[round(x, 1) for x in items]}"
        )

        print(
            f"       | Usage: "
            f"[{bar}{empty}] {percentage:5.1f}%"
        )

    print("+" + "-" * 38 + "+")


# ------------------------------------------------------------
# MAIN PROGRAM
# ------------------------------------------------------------

items = [
    0.5, 0.7, 0.3, 0.9, 0.2,
    0.6, 0.8, 0.4, 0.1, 0.5
]

capacity = 1.0

total_size = sum(items)

lower_bound = int(
    -(-total_size // capacity)
)

print("\n" + "=" * 60)
print("        BIN PACKING - APPROXIMATION")
print("=" * 60)

print("\n[ INPUT ]")

print("Items       :", items)
print("Bin Capacity:", capacity)
print("Total Size  :", round(total_size, 2))
print("Lower Bound :", lower_bound, "bins")

# Algorithms
ff = first_fit(items, capacity)
ffd = first_fit_decreasing(items, capacity)
bfd = best_fit_decreasing(items, capacity)

# Display
display_bins("FIRST FIT", ff, capacity)

display_bins(
    "FIRST FIT DECREASING",
    ffd,
    capacity
)

display_bins(
    "BEST FIT DECREASING",
    bfd,
    capacity
)

# ------------------------------------------------------------
# SUMMARY
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("                    SUMMARY")
print("=" * 60)

print(f"\n{'Algorithm':<25}{'Bins':>10}")

print("-" * 35)

print(f"{'First Fit':<25}{len(ff):>10}")
print(f"{'First Fit Decreasing':<25}{len(ffd):>10}")
print(f"{'Best Fit Decreasing':<25}{len(bfd):>10}")

print("\n" + "-" * 60)

if len(ffd) == lower_bound:

    print("FFD STATUS : OPTIMAL FOR THIS INSTANCE")

if len(bfd) == lower_bound:

    print("BFD STATUS : OPTIMAL FOR THIS INSTANCE")

print("\n>> Lower bound =", lower_bound)
print(">> FFD bins    =", len(ffd))
print(">> BFD bins    =", len(bfd))

print("\n" + "=" * 60)
print("BIN PACKING ANALYSIS COMPLETED")
print("=" * 60)