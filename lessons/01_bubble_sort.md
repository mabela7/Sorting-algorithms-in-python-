# Lesson 01 — Bubble Sort

## Goal
Understand adjacent comparisons, swaps, nested loops, passes, and an early-stop optimization.

## The idea
Walk from left to right comparing neighboring values. If the left value is larger than the right value, swap them. After one complete pass, the largest unsorted value has reached the right end. Repeat on the remaining unsorted section.

## Trace by hand
Input: `[5, 2, 4]`

- Compare 5 and 2 → swap → `[2, 5, 4]`
- Compare 5 and 4 → swap → `[2, 4, 5]`
- First pass is complete. The largest value, 5, is now fixed at the end.
- Next pass compares only 2 and 4. No swap occurs, so the algorithm can stop.

## Understand the variables
- `n`: number of values.
- `pass_number`: how many passes have completed.
- `index`: left position of the adjacent pair.
- `swapped`: records whether this pass changed the list.
- `n - pass_number - 1`: avoids comparing the sorted suffix and avoids going past the final adjacent pair.

## Run it
```bash
python algorithms/bubble_sort.py
```
Enter your own integers separated by spaces.

## Complexity
- Best: O(n), when the list is already sorted and early stopping is enabled.
- Average/worst: O(n²).
- Extra space: O(1).

## Exercises
1. Predict the list after every comparison for `[4, 1, 3, 2]`.
2. Why does the largest remaining value move right during a pass?
3. Remove the early-stop check. Does the result change? Does the amount of work change?
4. Change the comparison from `>` to `<`. What order do you get?
5. Count comparisons for a reversed list of 5 values.
