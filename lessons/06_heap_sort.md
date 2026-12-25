# Lesson 06 — Heap Sort

## Idea
A max heap is a complete binary tree where every parent is at least as large as its children. In an array:
- left child index = `2 * i + 1`
- right child index = `2 * i + 2`
- parent index = `(i - 1) // 2`

Build a max heap, swap its maximum root with the last item, shrink the heap, and restore the heap property.

## Dry run
For `[4, 10, 3, 5, 1]`, first rearrange into a max heap. Then repeatedly move the root (maximum) to the end of the active heap and sift the new root down.

## Complexity
Best, average, worst: O(n log n). Auxiliary space: O(1) in this iterative implementation. Heap sort is not stable.

## Exercises
1. Draw the tree represented by `[9, 5, 7, 1, 3]`.
2. Find the children of index 1.
3. Why does the active heap shrink after each extraction?
4. Explain the difference between building a heap and sorting with a heap.
