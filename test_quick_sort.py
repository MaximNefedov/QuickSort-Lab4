import unittest
from itertools import permutations
from random import Random
from unittest.mock import patch

from quick_sort import _choose_pivot_index, quick_sort


MODES = ("right", "median3", "random")


class QuickSortTestCase(unittest.TestCase):
    def assert_sorted_in_all_modes(self, values, expected):
        for mode in MODES:
            with self.subTest(pivot=mode):
                with patch("quick_sort.randrange", new=Random(42).randrange):
                    self.assertEqual(quick_sort(values.copy(), pivot=mode), expected)

    def test_shuffled_values(self):
        self.assert_sorted_in_all_modes([7, 2, 9, 1, 5], [1, 2, 5, 7, 9])

    def test_already_sorted(self):
        self.assert_sorted_in_all_modes([1, 2, 3, 4, 5], [1, 2, 3, 4, 5])

    def test_reverse_sorted(self):
        self.assert_sorted_in_all_modes([5, 4, 3, 2, 1], [1, 2, 3, 4, 5])

    def test_duplicate_values(self):
        self.assert_sorted_in_all_modes([4, 2, 4, 1, 2, 4], [1, 2, 2, 4, 4, 4])

    def test_all_values_equal(self):
        self.assert_sorted_in_all_modes([3, 3, 3, 3], [3, 3, 3, 3])

    def test_negative_values_and_zero(self):
        self.assert_sorted_in_all_modes([0, -4, 3, -1, 0], [-4, -1, 0, 0, 3])

    def test_empty_list(self):
        self.assert_sorted_in_all_modes([], [])

    def test_one_element(self):
        self.assert_sorted_in_all_modes([8], [8])

    def test_two_elements(self):
        self.assert_sorted_in_all_modes([2, 1], [1, 2])

    def test_right_pivot_uses_right_boundary_of_current_range(self):
        values = [99, 8, 3, 5, -99]
        self.assertEqual(_choose_pivot_index(values, 1, 3, "right"), 3)

    def test_median_of_three_uses_first_middle_and_last_values(self):
        for first, middle, last in permutations((2, 5, 8)):
            with self.subTest(first=first, middle=middle, last=last):
                values = [99, first, 20, middle, -20, last, -99]
                index = _choose_pivot_index(values, 1, 5, "median3")
                self.assertEqual(values[index], 5)

    def test_median_of_three_with_equal_candidates(self):
        values = [8, 2, 2]
        index = _choose_pivot_index(values, 0, 2, "median3")
        self.assertIn(index, (1, 2))

    def test_random_pivot_uses_both_range_boundaries(self):
        values = [99, 8, 3, 5, -99]
        for chosen_index in (1, 3):
            with self.subTest(chosen_index=chosen_index):
                with patch("quick_sort.randrange", return_value=chosen_index) as rand:
                    self.assertEqual(
                        _choose_pivot_index(values, 1, 3, "random"), chosen_index
                    )
                    rand.assert_called_once_with(1, 4)

    def test_selected_mode_reaches_each_partition(self):
        for mode in MODES:
            with self.subTest(pivot=mode):
                choose_pivot = patch(
                    "quick_sort._choose_pivot_index", wraps=_choose_pivot_index
                )
                with choose_pivot as choose:
                    with patch("quick_sort.randrange", new=Random(42).randrange):
                        quick_sort([4, 3, 2, 1], pivot=mode)

                self.assertGreaterEqual(choose.call_count, 2)
                for call in choose.call_args_list:
                    self.assertEqual(call.args[3], mode)

    def test_keeps_input_unchanged(self):
        for mode in MODES:
            with self.subTest(pivot=mode):
                values = [3, 1, 2]
                result = quick_sort(values, pivot=mode)
                self.assertEqual(values, [3, 1, 2])
                self.assertIsNot(result, values)

    def test_rejects_unknown_mode(self):
        with self.assertRaises(ValueError):
            quick_sort([2, 1], pivot="unknown")


if __name__ == "__main__":
    unittest.main()
