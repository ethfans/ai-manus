"""
Unit tests for the quicksort implementation.

Run with: python3 test_quicksort.py
"""

import unittest
from quicksort import quicksort, quicksort_inplace


class TestQuicksort(unittest.TestCase):
    """Test cases for the functional quicksort implementation."""
    
    def test_basic_sorting(self):
        """Test basic sorting of unsorted list."""
        arr = [3, 6, 8, 10, 1, 2, 1]
        result = quicksort(arr)
        self.assertEqual(result, [1, 1, 2, 3, 6, 8, 10])
        self.assertEqual(arr, [3, 6, 8, 10, 1, 2, 1])
    
    def test_empty_list(self):
        """Test sorting an empty list."""
        self.assertEqual(quicksort([]), [])
    
    def test_single_element(self):
        """Test sorting a single element list."""
        self.assertEqual(quicksort([5]), [5])
    
    def test_duplicate_elements(self):
        """Test sorting list with duplicate elements."""
        self.assertEqual(quicksort([5, 5, 5, 5]), [5, 5, 5, 5])
        self.assertEqual(quicksort([5, 1, 1, 2, 0, 0]), [0, 0, 1, 1, 2, 5])
    
    def test_already_sorted(self):
        """Test sorting an already sorted list."""
        self.assertEqual(quicksort([1, 2, 3, 4, 5]), [1, 2, 3, 4, 5])
    
    def test_reverse_sorted(self):
        """Test sorting a reverse sorted list."""
        self.assertEqual(quicksort([10, 9, 8, 7, 6, 5, 4, 3, 2, 1]),
                        [1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    
    def test_negative_numbers(self):
        """Test sorting list with negative numbers."""
        self.assertEqual(quicksort([-3, -1, -5, 0, 2, 8]), 
                        [-5, -3, -1, 0, 2, 8])
    
    def test_mixed_numbers(self):
        """Test sorting list with mixed positive and negative numbers."""
        self.assertEqual(quicksort([3, -1, 4, -5, 2, 0]), 
                        [-5, -1, 0, 2, 3, 4])
    
    def test_large_list(self):
        """Test sorting a larger list."""
        arr = list(range(100, 0, -1))
        result = quicksort(arr)
        self.assertEqual(result, list(range(1, 101)))


class TestQuicksortInplace(unittest.TestCase):
    """Test cases for the in-place quicksort implementation."""
    
    def test_basic_sorting(self):
        """Test basic sorting of unsorted list."""
        arr = [3, 6, 8, 10, 1, 2, 1]
        quicksort_inplace(arr)
        self.assertEqual(arr, [1, 1, 2, 3, 6, 8, 10])
    
    def test_empty_list(self):
        """Test sorting an empty list."""
        arr = []
        quicksort_inplace(arr)
        self.assertEqual(arr, [])
    
    def test_single_element(self):
        """Test sorting a single element list."""
        arr = [5]
        quicksort_inplace(arr)
        self.assertEqual(arr, [5])
    
    def test_duplicate_elements(self):
        """Test sorting list with duplicate elements."""
        arr = [5, 5, 5, 5]
        quicksort_inplace(arr)
        self.assertEqual(arr, [5, 5, 5, 5])
        
        arr = [5, 1, 1, 2, 0, 0]
        quicksort_inplace(arr)
        self.assertEqual(arr, [0, 0, 1, 1, 2, 5])
    
    def test_already_sorted(self):
        """Test sorting an already sorted list."""
        arr = [1, 2, 3, 4, 5]
        quicksort_inplace(arr)
        self.assertEqual(arr, [1, 2, 3, 4, 5])
    
    def test_reverse_sorted(self):
        """Test sorting a reverse sorted list."""
        arr = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
        quicksort_inplace(arr)
        self.assertEqual(arr, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    
    def test_negative_numbers(self):
        """Test sorting list with negative numbers."""
        arr = [-3, -1, -5, 0, 2, 8]
        quicksort_inplace(arr)
        self.assertEqual(arr, [-5, -3, -1, 0, 2, 8])
    
    def test_mixed_numbers(self):
        """Test sorting list with mixed positive and negative numbers."""
        arr = [3, -1, 4, -5, 2, 0]
        quicksort_inplace(arr)
        self.assertEqual(arr, [-5, -1, 0, 2, 3, 4])
    
    def test_large_list(self):
        """Test sorting a larger list."""
        arr = list(range(100, 0, -1))
        quicksort_inplace(arr)
        self.assertEqual(arr, list(range(1, 101)))
    
    def test_partial_range(self):
        """Test sorting with custom low and high parameters."""
        arr = [5, 3, 8, 1, 9, 2, 7]
        original_first_two = arr[:2].copy()
        quicksort_inplace(arr, 2, 5)
        self.assertEqual(arr[:2], original_first_two)
        self.assertEqual(arr[2:6], sorted([8, 1, 9, 2]))


class TestBothImplementations(unittest.TestCase):
    """Test that both implementations produce identical results."""
    
    def test_same_results(self):
        """Test that both implementations produce the same results."""
        test_cases = [
            [3, 6, 8, 10, 1, 2, 1],
            [64, 34, 25, 12, 22, 11, 90],
            [5, 2, 3, 1],
            [5, 1, 1, 2, 0, 0],
            [1],
            [],
            [5, 5, 5, 5],
            [-3, -1, -5, 0, 2, 8],
            [10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
            [1, 2, 3, 4, 5]
        ]
        
        for arr in test_cases:
            arr_copy = arr.copy()
            result_functional = quicksort(arr)
            quicksort_inplace(arr_copy)
            self.assertEqual(result_functional, arr_copy,
                           f"Mismatch for input: {arr}")


if __name__ == '__main__':
    unittest.main(verbosity=2)
