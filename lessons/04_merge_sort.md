# Lesson 04 — Merge Sort

## Idea: divide and conquer
1. Divide the list into two halves.
2. Recursively sort each half.
3. Merge the two sorted halves by repeatedly taking the smaller front value.

Keep dividing until each piece has zero or one item; those pieces are already sorted.

## Dry run
`[4, 1, 3, 2]` → split into `[4, 1]` and `[3, 2]`.
Split again into single values. Merge `[4]` + `[1]` → `[1, 4]`; merge `[3]` + `[2]` → `[2, 3]`. Final merge → `[1, 2, 3, 4]`.

## Recursion
Each call solves a smaller version of the same problem. The base case is a list of length 0 or 1; without it, recursion would not stop.

## Complexity
Best, average, worst: O(n log n). Extra space: O(n) for the straightforward list-based implementation. Stable when equal values are taken from the left half first.

## Exercises
1. Draw every split for 8 values.
2. Explain the base case in your own words.
3. Why must both halves be sorted before merging?
4. Count the merge levels for 8 values.
