import unittest

from algorithms.bubble_sort import bubble_sort
from algorithms.selection_sort import selection_sort
from algorithms.insertion_sort import insertion_sort
from algorithms.merge_sort import merge_sort
from algorithms.quick_sort import quick_sort
from algorithms.heap_sort import heap_sort


class SortingTests(unittest.TestCase):
    def setUp(self):
        self.cases = [
            [],
            [1],
            [3, 1, 2],
            [5, 4, 3, 2, 1],
            [1, 2, 3, 4],
            [4, 2, 4, 1, 2],
            [-3, 0, 8, -1],
        ]

    def test_all_algorithms(self):
        algorithms = [
            bubble_sort, selection_sort, insertion_sort,
            merge_sort, quick_sort, heap_sort,
        ]
        for algorithm in algorithms:
            for original in self.cases:
                with self.subTest(algorithm=algorithm.__name__, values=original):
                    actual = algorithm(original.copy(), trace=False)
                    self.assertEqual(actual, sorted(original))


if __name__ == "__main__":
    unittest.main()
