# 2 Sum – Count Distinct Pairs with Given Sum

## Problem Statement

Given an array `arr[]` of size `n` and an integer `target`, count the number of **distinct pairs of values** whose sum is equal to the target.

A pair is considered distinct based on its values, not its indices. Duplicate pairs should be counted only once.

### Example 1

**Input:**
```python
arr = [5, 6, 5, 7, 7, 8]
target = 13
```

**Output:**
```text
2
```

**Explanation:**

The distinct pairs whose sum is 13 are:

- `(5, 8)` → 5 + 8 = 13
- `(6, 7)` → 6 + 7 = 13

Therefore, the answer is `2`.

### Example 2

**Input:**
```python
arr = [2, 6, 7, 1, 8, 3]
target = 10
```

**Output:**
```text
2
```

**Explanation:**

The distinct pairs are:

- `(2, 8)` → 2 + 8 = 10
- `(3, 7)` → 3 + 7 = 10

Therefore, the answer is `2`.

---

## Approach: Two Pointers

The Two Pointers technique is used to find pairs efficiently in a sorted array.

First, sort the array. Then initialize two pointers:

- `left` points to the first element.
- `right` points to the last element.

At each iteration, calculate the sum of the elements at both pointers.

### Algorithm

1. Sort the array in ascending order.
2. Initialize `left = 0`.
3. Initialize `right = len(arr) - 1`.
4. Initialize `count = 0`.
5. While `left < right`:
   - Calculate `total = arr[left] + arr[right]`.
   - If `total == target`:
     - Increment `count`.
     - Store the current values.
     - Skip duplicate values using both pointers.
   - If `total < target`, move `left` forward.
   - If `total > target`, move `right` backward.
6. Return `count`.

---

## Python Solution

```python
class Solution:
    def countPairs(self, arr, target):
        arr.sort()

        left = 0
        right = len(arr) - 1
        count = 0

        while left < right:
            total = arr[left] + arr[right]

            if total == target:
                count += 1

                left_value = arr[left]
                right_value = arr[right]

                # Skip duplicate values
                while left < right and arr[left] == left_value:
                    left += 1

                while left < right and arr[right] == right_value:
                    right -= 1

            elif total < target:
                left += 1

            else:
                right -= 1

        return count
```

---

## Dry Run

**Input:**
```python
arr = [5, 6, 5, 7, 7, 8]
target = 13
```

After sorting:

```text
[5, 5, 6, 7, 7, 8]
```

| Left | Right | Sum | Action |
|---|---|---|---|
| 5 | 8 | 13 | Found pair (5, 8) |
| 5 | 7 | 12 | Move left pointer |
| 6 | 7 | 13 | Found pair (6, 7) |

**Final Output:**
```text
2
```

---

## Complexity Analysis

| Complexity | Value | Explanation |
|---|---|---|
| Time Complexity | `O(n log n)` | Sorting takes O(n log n), and the Two Pointers traversal takes O(n). |
| Auxiliary Space | `O(1)` | The algorithm uses only a constant number of pointer and variable references, excluding sorting implementation memory. |

---

## Key Concepts

- Sorting
- Two Pointers
- Duplicate Handling
- Array Traversal

## Key Learning

The Two Pointers technique reduces the pair-searching process from a possible `O(n²)` brute-force approach to `O(n)` after sorting.

Skipping duplicate values ensures that each distinct value pair is counted only once.

---

**Language:** Python 3

**Topic:** Array / Two Pointers
