# Quicksort Algorithm Implementation

This repository contains a comprehensive Python implementation of the quicksort algorithm, one of the most efficient general-purpose sorting algorithms.

## Overview

Quicksort is a divide-and-conquer algorithm that works by:
1. Selecting a 'pivot' element from the array
2. Partitioning the other elements into two sub-arrays according to whether they are less than or greater than the pivot
3. Recursively sorting the sub-arrays

## Features

This implementation provides **two versions** of quicksort:

### 1. `quicksort(arr)` - Functional Approach
- Returns a new sorted list
- Does not modify the original list
- More Pythonic and easier to understand
- Uses list comprehensions for partitioning
- Space complexity: O(n)

### 2. `quicksort_inplace(arr)` - In-Place Approach
- Sorts the list in-place
- Modifies the original list
- More memory efficient
- Uses the Lomuto partition scheme
- Space complexity: O(log n) for recursion stack

## Time Complexity

| Case | Complexity |
|------|------------|
| Best | O(n log n) |
| Average | O(n log n) |
| Worst | O(n²) |

The worst case occurs when the pivot is always the smallest or largest element (e.g., already sorted array).

## Usage

### Basic Usage

```python
from quicksort import quicksort, quicksort_inplace

# Using functional approach (returns new list)
original = [3, 6, 8, 10, 1, 2, 1]
sorted_list = quicksort(original)
print(sorted_list)  # [1, 1, 2, 3, 6, 8, 10]
print(original)     # [3, 6, 8, 10, 1, 2, 1] - unchanged

# Using in-place approach (modifies original)
numbers = [64, 34, 25, 12, 22, 11, 90]
quicksort_inplace(numbers)
print(numbers)  # [11, 12, 22, 25, 34, 64, 90]
```

### Running the Demo

The module includes a comprehensive demonstration with various test cases:

```bash
python3 quicksort.py
```

This will run test cases including:
- Regular unsorted arrays
- Arrays with duplicates
- Single element arrays
- Empty arrays
- Already sorted arrays
- Reverse sorted arrays
- Arrays with negative numbers

### Running Tests

Run the built-in doctests:

```bash
python3 -m doctest quicksort.py -v
```

## Edge Cases Handled

The implementation properly handles:
- ✅ Empty lists: `[]`
- ✅ Single element lists: `[5]`
- ✅ Lists with duplicate values: `[5, 5, 5, 5]`
- ✅ Already sorted lists: `[1, 2, 3, 4, 5]`
- ✅ Reverse sorted lists: `[5, 4, 3, 2, 1]`
- ✅ Lists with negative numbers: `[-3, -1, -5, 0, 2, 8]`

## Implementation Details

### Functional Approach (`quicksort`)

Uses the middle element as the pivot and creates three lists:
- **left**: Elements less than pivot
- **middle**: Elements equal to pivot
- **right**: Elements greater than pivot

Then recursively sorts the left and right lists and concatenates them.

### In-Place Approach (`quicksort_inplace`)

Uses the **Lomuto partition scheme**:
1. Selects the last element as the pivot
2. Partitions the array such that all smaller elements are on the left
3. Places the pivot in its correct position
4. Recursively sorts the left and right subarrays

## When to Use Which Version

### Use `quicksort()` when:
- You need to preserve the original list
- Code readability is more important than memory efficiency
- Working with immutable data structures
- The list is relatively small

### Use `quicksort_inplace()` when:
- Memory efficiency is critical
- You're sorting very large arrays
- You don't need to preserve the original array
- Performance is a priority

## Comparison with Python's Built-in Sort

Python's built-in `sorted()` and `list.sort()` use **Timsort**, which is generally more efficient than quicksort for real-world data because it:
- Is stable (preserves order of equal elements)
- Has O(n) best case performance
- Performs better on partially sorted data

However, quicksort is still valuable for:
- Educational purposes
- Understanding algorithm design
- Specific use cases where its characteristics are beneficial
- Implementing custom comparison logic

## Examples

```python
# Example 1: Sorting integers
numbers = [3, 6, 8, 10, 1, 2, 1]
print(quicksort(numbers))  # [1, 1, 2, 3, 6, 8, 10]

# Example 2: Sorting floats
decimals = [3.14, 2.71, 1.41, 1.73]
print(quicksort(decimals))  # [1.41, 1.73, 2.71, 3.14]

# Example 3: In-place sorting
data = [5, 2, 3, 1]
quicksort_inplace(data)
print(data)  # [1, 2, 3, 5]

# Example 4: Already sorted
sorted_data = [1, 2, 3, 4, 5]
print(quicksort(sorted_data))  # [1, 2, 3, 4, 5]

# Example 5: Reverse sorted
reverse = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
quicksort_inplace(reverse)
print(reverse)  # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
```

## License

This implementation follows Python best practices and is provided as-is for educational and practical use.
