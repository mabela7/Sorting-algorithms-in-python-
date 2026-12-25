# Lesson 05 — Quick Sort

## Idea
Choose a pivot. Partition the data so values less than or equal to the pivot go to its left and larger values go to its right. Then recursively sort the two sides.

This repository uses the last item as the pivot to keep the first implementation readable.

## Dry run
For `[4, 2, 7, 1]`, pivot = 1. Partition places 1 at its final position, leaving the left side empty and the right side `[2, 7, 4]`. Recursively partition the right side.

## Complexity
Best/average: O(n log n). Worst: O(n²), for example when a poor pivot repeatedly creates a very uneven partition. Average recursion space: O(log n); worst recursion space: O(n).

## Exercises
1. Trace partitioning `[5, 2, 8, 1, 4]` with pivot 4.
2. What does the pivot's final index tell you?
3. Why can an already sorted list be bad for this last-element-pivot version?
4. Research randomized or median-of-three pivot selection.
