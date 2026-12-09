
# Count Triplets with Sum Smaller than Target

## Problem Statement

Given an array `arr[]` of distinct integers and an integer `target`, count the number of unique triplets whose sum is strictly less than `target`.

A triplet is identified by the three elements it contains. Different permutations of the same three elements are counted as one triplet.

### Examples

**Example 1**

Input:
```text
arr = [-2, 0, 1, 3]
target = 2
```

Output:
```text
2
```

Explanation:

The triplets whose sum is less than `2` are:

- `(-2, 0, 1)` → sum = -1
- `(-2, 0, 3)` → sum = 1

**Example 2**

Input:
```text
arr = [5, 1, 3, 4, 7]
target = 12
```

Output:
```text
4
```

Explanation:

The valid triplets are:

- `(1, 3, 4)` → sum = 8
- `(1, 3, 5)` → sum = 9
- `(1, 3, 7)` → sum = 11
- `(1, 4, 5)` → sum = 10

## Constraints

- `1 <= target <= 10^5`
- `3 <= arr.length <= 10^3`
- `-10^3 <= arr[i] <= 10^3`
- All array elements are distinct.

## Approach: Sorting + Two Pointers

A brute-force solution checks every possible triplet using three nested loops.

Its time complexity is `O(n^3)`, which can be inefficient for larger arrays.

We can optimize the solution using sorting and the two-pointer technique.

### Algorithm

1. Sort the array in ascending order.
2. Iterate through the array using index `i`.
3. Set `left = i + 1` and `right = n - 1`.
4. Calculate the sum of the three elements.
5. If the sum is smaller than the target:
   - All elements between `left` and `right` can form valid triplets with the fixed element.
   - Add `right - left` to the count.
   - Move `left` forward.
6. Otherwise, move `right` backward.
7. Return the total count.

## Python Solution

```python
class Solution:
    def countTriplets(self, arr, target):
        arr.sort()
        n = len(arr)
        count = 0

        for i in range(n - 2):
            left = i + 1
            right = n - 1

            while left < right:
                total = arr[i] + arr[left] + arr[right]

                if total < target:
                    count += right - left
                    left += 1
                else:
                    right -= 1

        return count
```

## Complexity Analysis

### Time Complexity

- Sorting: `O(n log n)`
- Two-pointer traversal: `O(n^2)`

Overall:

`O(n^2)`

### Space Complexity

`O(1)` auxiliary space, excluding the space used internally by sorting.

## Key Learning Points

- Sorting makes the two-pointer technique possible.
- Fixing one element reduces the problem to finding valid pairs.
- When the sum is smaller than the target, count multiple valid pairs at once.
- Use `right - left` instead of checking every pair individually.
- This problem is a useful application of the Two Pointer pattern.

## Tags

`Array` `Sorting` `Two Pointers` `DSA` `Python` `GeeksforGeeks`
