def bubble_sort(values, trace=True):
    """Sort values in place using bubble sort and return the list."""
    n = len(values)

    for pass_number in range(n - 1):
        swapped = False
        if trace:
            print(f"\nPASS {pass_number + 1}")

        for index in range(n - pass_number - 1):
            left = values[index]
            right = values[index + 1]
            if trace:
                print(f"Compare {left} and {right}")

            if left > right:
                values[index], values[index + 1] = right, left
                swapped = True
                if trace:
                    print("  Swap ->", values)
            elif trace:
                print("  Keep  ->", values)

        if not swapped:
            if trace:
                print("No swaps in this pass: already sorted.")
            break

    return values


if __name__ == "__main__":
    numbers = list(map(int, input("Enter integers separated by spaces: ").split()))
    print("Starting:", numbers)
    print("Sorted:  ", bubble_sort(numbers))
