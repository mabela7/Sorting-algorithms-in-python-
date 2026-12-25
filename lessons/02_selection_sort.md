# Lesson 02 — Selection Sort

## Idea
Maintain a sorted section on the left. For each position, scan the remaining unsorted section to find its smallest value, then swap that value into the current position.

## Dry run
`[6, 3, 8, 1]`
- At position 0, minimum is 1. Swap it with 6 → `[1, 3, 8, 6]`.
- At position 1, minimum of `[3, 8, 6]` is 3. It stays.
- At position 2, minimum of `[8, 6]` is 6. Swap → `[1, 3, 6, 8]`.

## Key distinction
Selection sort scans the entire unsorted section before placing one value. Bubble sort compares adjacent pairs and may perform many swaps during a pass.

## Complexity
Best, average, worst: O(n²). Extra space: O(1). Standard selection sort is generally not stable.

## Exercises
1. Trace `[9, 4, 7, 2]` by hand.
2. How many minimum searches are performed for 5 values?
3. Why can selection sort make fewer swaps than bubble sort?
4. Modify it for descending order.
