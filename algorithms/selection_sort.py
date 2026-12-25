def selection_sort(values, trace=True):
    """Sort values in place by repeatedly selecting the minimum."""
    n = len(values)

    for start in range(n - 1):
        minimum_index = start
        if trace:
            print(f"\nPOSITION {start}: current minimum is {values[minimum_index]}")

        for index in range(start + 1, n):
            if trace:
                print(f"Compare candidate {values[index]} with minimum {values[minimum_index]}")
            if values[index] < values[minimum_index]:
                minimum_index = index
                if trace:
                    print("  New minimum:", values[minimum_index])

        values[start], values[minimum_index] = values[minimum_index], values[start]
        if trace:
            print("Place minimum ->", values)

    return values


if __name__ == "__main__":
    numbers = list(map(int, input("Enter integers separated by spaces: ").split()))
    print("Starting:", numbers)
    print("Sorted:  ", selection_sort(numbers))
