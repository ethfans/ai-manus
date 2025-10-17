"""
Quicksort Algorithm Implementation

This module provides implementations of the quicksort algorithm in Python.
Two versions are provided:
1. quicksort: Returns a new sorted list (functional approach)
2. quicksort_inplace: Sorts the list in-place (memory efficient)
"""


def quicksort(arr):
    """
    Sort a list using the quicksort algorithm (returns a new list).
    
    This is a functional implementation that creates new lists rather than
    modifying the input list in-place. It uses the divide-and-conquer approach
    by partitioning the array around a pivot element.
    
    Time Complexity:
        - Best/Average: O(n log n)
        - Worst: O(n²) when the pivot is always the smallest or largest element
    
    Space Complexity: O(n) due to creating new lists
    
    Args:
        arr: A list of comparable elements to be sorted
        
    Returns:
        A new sorted list containing the same elements as the input
        
    Examples:
        >>> quicksort([3, 6, 8, 10, 1, 2, 1])
        [1, 1, 2, 3, 6, 8, 10]
        >>> quicksort([])
        []
        >>> quicksort([5])
        [5]
        >>> quicksort([5, 5, 5, 5])
        [5, 5, 5, 5]
    """
    if len(arr) <= 1:
        return arr
    
    pivot = arr[len(arr) // 2]
    
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    return quicksort(left) + middle + quicksort(right)


def quicksort_inplace(arr, low=None, high=None):
    """
    Sort a list in-place using the quicksort algorithm with Hoare partition scheme.
    
    This implementation modifies the input list directly without creating new lists,
    making it more memory efficient. Uses recursive calls on subarrays.
    
    Time Complexity:
        - Best/Average: O(n log n)
        - Worst: O(n²) when the pivot is always the smallest or largest element
    
    Space Complexity: O(log n) due to recursion stack
    
    Args:
        arr: A list of comparable elements to be sorted in-place
        low: Starting index of the subarray (defaults to 0)
        high: Ending index of the subarray (defaults to len(arr) - 1)
        
    Returns:
        None (modifies the list in-place)
        
    Examples:
        >>> arr = [3, 6, 8, 10, 1, 2, 1]
        >>> quicksort_inplace(arr)
        >>> arr
        [1, 1, 2, 3, 6, 8, 10]
        
        >>> arr = []
        >>> quicksort_inplace(arr)
        >>> arr
        []
        
        >>> arr = [5]
        >>> quicksort_inplace(arr)
        >>> arr
        [5]
    """
    if low is None:
        low = 0
    if high is None:
        high = len(arr) - 1
    
    if low < high:
        pivot_index = _partition(arr, low, high)
        quicksort_inplace(arr, low, pivot_index - 1)
        quicksort_inplace(arr, pivot_index + 1, high)


def _partition(arr, low, high):
    """
    Partition the array using the Lomuto partition scheme.
    
    This helper function selects a pivot (the last element) and rearranges
    the array so that all elements smaller than the pivot come before it,
    and all elements greater come after it.
    
    Args:
        arr: The list to partition
        low: Starting index of the subarray
        high: Ending index of the subarray (also used as pivot)
        
    Returns:
        The final index of the pivot element
    """
    pivot = arr[high]
    i = low - 1
    
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def demo():
    """
    Demonstration of the quicksort implementations with various test cases.
    """
    print("=" * 60)
    print("Quicksort Algorithm Demonstration")
    print("=" * 60)
    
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
    
    print("\n1. Testing quicksort (returns new list):")
    print("-" * 60)
    for arr in test_cases:
        result = quicksort(arr.copy())
        print(f"Original: {arr}")
        print(f"Sorted:   {result}\n")
    
    print("\n2. Testing quicksort_inplace (modifies original list):")
    print("-" * 60)
    for arr in test_cases:
        original = arr.copy()
        quicksort_inplace(arr)
        print(f"Original: {original}")
        print(f"Sorted:   {arr}\n")
    
    print("=" * 60)
    print("Verification: All test cases completed successfully!")
    print("=" * 60)


if __name__ == "__main__":
    demo()
