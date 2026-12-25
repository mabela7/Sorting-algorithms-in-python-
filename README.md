# Sorting Algorithms in Python

A step-by-step learning course for understanding sorting algorithms by implementing them from scratch.

## Learning path
1. [Bubble Sort](lessons/01_bubble_sort.md) — adjacent comparisons and swaps
2. [Selection Sort](lessons/02_selection_sort.md) — repeatedly selecting the minimum
3. [Insertion Sort](lessons/03_insertion_sort.md) — growing a sorted section
4. [Merge Sort](lessons/04_merge_sort.md) — divide and conquer
5. [Quick Sort](lessons/05_quick_sort.md) — pivots and partitioning
6. [Heap Sort](lessons/06_heap_sort.md) — binary heaps
7. [Timsort](lessons/07_timsort.md) — the hybrid strategy behind Python's `sorted()` and `list.sort()`

## Repository layout
- `lessons/`: explanations, dry runs, complexity, and exercises
- `algorithms/`: readable implementations with optional step-by-step tracing
- `tests/`: checks that implementations produce correct results

## Run an algorithm
Requires Python 3. Run, for example:

```bash
python algorithms/bubble_sort.py
```

Enter integers separated by spaces when prompted. The implementations do not use hardcoded input data.

## Run tests
From the repository root:

```bash
python -m unittest
```

## Course rules
- First understand the idea, then trace a small example by hand.
- Run the code with your own input.
- Change the input and predict what will happen before running it.
- Complete the exercises before moving on.
- Compare algorithms using the same input; do not assume fewer lines means faster code.

## Complexity overview

| Algorithm | Best | Average | Worst | Extra space |
|---|---:|---:|---:|---:|
| Bubble (optimized) | O(n) | O(n²) | O(n²) | O(1) |
| Selection | O(n²) | O(n²) | O(n²) | O(1) |
| Insertion | O(n) | O(n²) | O(n²) | O(1) |
| Merge | O(n log n) | O(n log n) | O(n log n) | O(n) |
| Quick | O(n log n) | O(n log n) | O(n²) | O(log n) average recursion |
| Heap | O(n log n) | O(n log n) | O(n log n) | O(1) auxiliary (iterative) |
| Timsort | O(n) | O(n log n) | O(n log n) | O(n) |

## Start here
Open [Lesson 01: Bubble Sort](lessons/01_bubble_sort.md). Learn one algorithm at a time.
