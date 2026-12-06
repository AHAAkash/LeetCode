# LeetCode 977 — Squares of a Sorted Array

## Problem

**LeetCode:** [Squares of a Sorted Array](https://leetcode.com/problems/squares-of-a-sorted-array/)

**Difficulty:** Easy

Given an integer array `a` sorted in non-decreasing order, return an array of the squares of each number, also sorted in non-decreasing order.

### Example

**Input:**
```python
a = [-4, -1, 0, 3, 10]
```

**Output:**
```python
[0, 1, 9, 16, 100]
```

**Explanation:**

After squaring each element:

```python
[16, 1, 0, 9, 100]
```

The squared values must be arranged in ascending order.

---

## My Approach: Split, Square, Reverse, and Merge

Instead of using the traditional two-pointer approach directly on the original array, I use a **split-and-merge approach**.

### Algorithm

1. Create two empty arrays:
   - `neg` — stores negative numbers.
   - `pos` — stores non-negative numbers.

2. Traverse the original array and divide the elements into these two arrays.

3. Square every element in the `neg` array.

4. Reverse the squared `neg` array.
   - Negative numbers are originally stored in ascending order.
   - After squaring, their values become descending.
   - Reversing the array makes it ascending.

5. Square every element in the `pos` array.
   - Since the non-negative numbers were already sorted, their squares remain sorted.

6. Create a result array of size `n + m`, where:
   - `n` is the length of `neg`.
   - `m` is the length of `pos`.

7. Use two pointers to merge the two sorted arrays:
   - Compare the current elements of `neg` and `pos`.
   - Insert the smaller value into the result array.
   - Move the corresponding pointer forward.

8. Copy any remaining elements into the result array.

9. Return the result array.

---

## Python Solution

```python
class Solution:
    def sortedSquares(self, a: list[int]) -> list[int]:
        siz = len(a)

        neg = []
        pos = []

        # Step 1: Split negative and non-negative elements
        for i in range(siz):
            if a[i] < 0:
                neg.append(a[i])
            else:
                pos.append(a[i])

        # Case 1: No negative elements
        if len(neg) == 0:
            for i in range(len(pos)):
                pos[i] = pos[i] * pos[i]

            return pos

        # Case 2: No non-negative elements
        if len(pos) == 0:
            for i in range(len(neg)):
                neg[i] = neg[i] * neg[i]

            neg.reverse()
            return neg

        n = len(neg)
        m = len(pos)

        res = [0] * (n + m)

        # Step 2: Square negative elements
        for i in range(n):
            neg[i] = neg[i] * neg[i]

        # Step 3: Reverse to make ascending order
        neg.reverse()

        # Step 4: Square non-negative elements
        for i in range(m):
            pos[i] = pos[i] * pos[i]

        # Step 5: Merge both sorted arrays
        i = 0
        j = 0
        index = 0

        while i < n and j < m:
            if neg[i] <= pos[j]:
                res[index] = neg[i]
                i += 1
            else:
                res[index] = pos[j]
                j += 1

            index += 1

        # Add remaining negative elements
        while i < n:
            res[index] = neg[i]
            i += 1
            index += 1

        # Add remaining non-negative elements
        while j < m:
            res[index] = pos[j]
            j += 1
            index += 1

        return res
```

---

## Dry Run

**Input:**
```python
a = [-4, -1, 0, 3, 10]
```

### Step 1: Split the array

```python
neg = [-4, -1]
pos = [0, 3, 10]
```

### Step 2: Square the negative elements

```python
neg = [16, 1]
```

### Step 3: Reverse the negative array

```python
neg = [1, 16]
```

### Step 4: Square the non-negative elements

```python
pos = [0, 9, 100]
```

Now both arrays are sorted:

```python
neg = [1, 16]
pos = [0, 9, 100]
```

### Step 5: Merge the arrays

Compare the elements using two pointers:

```text
1 vs 0    → take 0
1 vs 9    → take 1
16 vs 9   → take 9
16 vs 100 → take 16
Remaining → take 100
```

**Final result:**

```python
[0, 1, 9, 16, 100]
```

---

## Complexity Analysis

Let `n` be the number of elements in the input array.

| Operation | Complexity |
|---|---|
| Splitting the array | O(n) |
| Squaring elements | O(n) |
| Reversing the negative array | O(n) |
| Merging the arrays | O(n) |
| **Total Time Complexity** | **O(n)** |
| **Space Complexity** | **O(n)** |

The algorithm uses additional arrays to store the negative numbers, non-negative numbers, and final result.

---

## Key Concepts

- Array traversal
- Array splitting
- Two pointers
- Reversing an array
- Merging two sorted arrays
- Time and space complexity

---

## Learning Note

This solution demonstrates how a sorted array can be divided into two parts, transformed independently, and merged efficiently.

The approach takes **O(n) time**, avoiding the O(n log n) time required by sorting the squared values afterward.

