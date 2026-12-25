# Lesson 07 — Timsort (Python's built-in sort)

## What it is
Python's `list.sort()` and `sorted()` use Timsort, a stable adaptive hybrid sorting algorithm. It detects naturally ordered runs, uses insertion-sort-like handling for small runs, and merges runs efficiently.

## Try it
```python
values = [8, 3, 4, 1, 9]
new_values = sorted(values)  # returns a new list
values.sort()                # changes the existing list
```

## What to investigate
1. Compare `sorted(values)` with `values.sort()`.
2. What does stable sorting mean when two records have the same key?
3. Why can existing ordered runs make sorting faster?
4. Use `timeit` to compare built-in sorting with the educational algorithms on different input sizes.

## Complexity
Best: O(n) on highly ordered data. Average/worst: O(n log n). It uses additional memory during merging. Exact implementation details are specific to the Python version.
