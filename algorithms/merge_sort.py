def merge_sort(values, trace=True, depth=0):
    """Return a new sorted list using recursive divide and conquer."""
    indent = "  " * depth
    if len(values) <= 1:
        return values[:]

    middle = len(values) // 2
    left = values[:middle]
    right = values[middle:]

    if trace:
        print(f"{indent}Split {values} into {left} and {right}")

    left = merge_sort(left, trace, depth + 1)
    right = merge_sort(right, trace, depth + 1)

    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])

    if trace:
        print(f"{indent}Merge -> {merged}")
    return merged


if __name__ == "__main__":
    numbers = list(map(int, input("Enter integers separated by spaces: ").split()))
    print("Starting:", numbers)
    print("Sorted:  ", merge_sort(numbers))
