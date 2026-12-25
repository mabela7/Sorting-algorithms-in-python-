def quick_sort(values, trace=True):
    """Return a sorted copy using recursive quick sort (last item as pivot)."""
    items = values[:]

    def partition(low, high):
        pivot = items[high]
        boundary = low - 1
        if trace:
            print(f"\nPartition {items[low:high + 1]} using pivot {pivot}")

        for scan in range(low, high):
            if trace:
                print(f"Compare {items[scan]} with pivot {pivot}")
            if items[scan] <= pivot:
                boundary += 1
                items[boundary], items[scan] = items[scan], items[boundary]
                if trace:
                    print("  Move smaller/equal left ->", items)

        items[boundary + 1], items[high] = items[high], items[boundary + 1]
        pivot_position = boundary + 1
        if trace:
            print(f"Pivot {pivot} placed at index {pivot_position}: {items}")
        return pivot_position

    def sort(low, high):
        if low < high:
            pivot_position = partition(low, high)
            sort(low, pivot_position - 1)
            sort(pivot_position + 1, high)

    sort(0, len(items) - 1)
    return items


if __name__ == "__main__":
    numbers = list(map(int, input("Enter integers separated by spaces: ").split()))
    print("Starting:", numbers)
    print("Sorted:  ", quick_sort(numbers))
