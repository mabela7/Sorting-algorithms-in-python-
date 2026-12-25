# Lesson 03 — Insertion Sort

## Idea
Treat the first item as a sorted section. Take the next item, shift larger items one position right, and insert the current item into the gap.

## Dry run
`[5, 2, 4]`
- Sorted section: `[5]`; current value: 2.
- Shift 5 right; insert 2 → `[2, 5, 4]`.
- Current value: 4. Shift 5 right; insert 4 → `[2, 4, 5]`.

## Key variables
- `current`: value being inserted.
- `position`: location where it may fit.
- The while loop shifts values; it does not discard them.

## Complexity
Best: O(n) for already sorted input. Average/worst: O(n²). Extra space: O(1). Stable when shifting only values strictly greater than current.

## Exercises
1. Trace `[7, 3, 5, 2]`.
2. Why do we save `current` before shifting?
3. Why is the condition `position > 0` necessary?
4. Try an already sorted list and count shifts.
