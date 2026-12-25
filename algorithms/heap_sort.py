def heap_sort(values, trace=True):
    """Sort values in place using a max heap."""
    n = len(values)

    def sift_down(root, end):
        while True:
            largest = root
            left = 2 * root + 1
            right = 2 * root + 2

            if left < end and values[left] > values[largest]:
                largest = left
            if right < end and values[right] > values[largest]:
                largest = right
            if largest == root:
                return

            values[root], values[largest] = values[largest], values[root]
            if trace:
                print("  Heap adjustment ->", values[:end], "| sorted:", values[end:])
            root = largest

    if trace:
        print("Build max heap")
    for root in range(n // 2 - 1, -1, -1):
        sift_down(root, n)

    if trace:
        print("Max heap:", values)

    for end in range(n - 1, 0, -1):
        values[0], values[end] = values[end], values[0]
        if trace:
            print(f"Move maximum to index {end} ->", values)
        sift_down(0, end)

    return values


if __name__ == "__main__":
    numbers = list(map(int, input("Enter integers separated by spaces: ").split()))
    print("Starting:", numbers)
    print("Sorted:  ", heap_sort(numbers))
