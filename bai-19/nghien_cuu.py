"""Benchmark duplicate-code detection with sorting and collections.Counter."""

from collections import Counter
import platform
import sys
import timeit


ORDER_COUNT = 200_000
UNIQUE_CODE_COUNT = 150_000
REPEAT_COUNT = 5


def duplicate_codes_sort(orders):
    """Find duplicate codes by sorting a separate list of codes."""
    codes = sorted(order["code"] for order in orders)
    duplicates = []
    previous_code = None
    run_length = 0

    for code in codes:
        if code != previous_code:
            previous_code = code
            run_length = 1
        else:
            if run_length == 1:
                duplicates.append(code)
            run_length += 1

    return duplicates


def duplicate_codes_counter(orders):
    """Find duplicate codes with Counter and sort the result."""
    counts = Counter(order["code"] for order in orders)
    return sorted(code for code, count in counts.items() if count > 1)


def make_orders():
    """Create the 200,000-order benchmark data set."""
    return [
        {"code": f"DH{index % UNIQUE_CODE_COUNT:06d}"}
        for index in range(ORDER_COUNT)
    ]


def main():
    orders = make_orders()
    sorted_result = duplicate_codes_sort(orders)
    counter_result = duplicate_codes_counter(orders)
    if sorted_result != counter_result:
        raise AssertionError("The algorithms returned different results.")
    if sorted_result != sorted(sorted_result):
        raise AssertionError("The duplicate-code result is not sorted.")

    sort_times = timeit.repeat(
        lambda: duplicate_codes_sort(orders), number=1, repeat=REPEAT_COUNT
    )
    counter_times = timeit.repeat(
        lambda: duplicate_codes_counter(orders), number=1, repeat=REPEAT_COUNT
    )

    print(f"Python: {sys.version.split()[0]}")
    print(f"Platform: {platform.platform()}")
    print(f"Orders: {len(orders):,}")
    print(f"Duplicate codes: {len(sorted_result):,}")
    print(f"Runs per method: {REPEAT_COUNT}; one call per run")
    print()
    print("| Method | Times (seconds) | Best (seconds) |")
    print("|---|---:|---:|")
    print(
        "| Sorting a copy | "
        + ", ".join(f"{elapsed:.6f}" for elapsed in sort_times)
        + f" | {min(sort_times):.6f} |"
    )
    print(
        "| Counter + sorted | "
        + ", ".join(f"{elapsed:.6f}" for elapsed in counter_times)
        + f" | {min(counter_times):.6f} |"
    )
    print()
    print("Results are identical and in ascending order.")


if __name__ == "__main__":
    main()
