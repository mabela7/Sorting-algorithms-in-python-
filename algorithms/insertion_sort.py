def insertion_sort(values, trace=True):
    """Sort values in place by inserting each item into the sorted left side."""
    for index in range(1, len(values)):
        current = values[index]
        position = index
        if trace:
            print(f"\nInsert {current} into the sorted section {values[:index]}")

        while position > 0 and values[position - 1] > current:
            values[position] = values[position - 1]
            position -= 1
            if trace:
                print("  Shift ->", values)

        values[position] = current
        if trace:
            print("  Insert ->", values)

    return values


if __name__ == "__main__":
    numbers = list(map(int, input("Enter integers separated by spaces: ").split()))
    print("Starting:", numbers)
    print("Sorted:  ", insertion_sort(numbers))
