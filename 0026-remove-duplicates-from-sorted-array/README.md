# LeetCode 977 — Squares of a Sorted Array

## Problem

**LeetCode:** [Squares of a Sorted Array](https://leetcode.com/problems/squares-of-a-sorted-array/)

**Difficulty:** Easy

Given an integer array `nums` sorted in non-decreasing order, return an array of the squares of each number, also sorted in non-decreasing order.

### Example

**Input:**
```python
nums = [-4, -1, 0, 3, 10]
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

# Approach 1: Split, Square, Reverse, and Merge

Instead of using the traditional two-pointer approach directly on the original array, I use a **split-and-merge approach**.

## Algorithm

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

## Python Solution

```python
class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        n = len(nums)

        neg = []
        pos = []

        # Step 1: Split negative and non-negative elements
        for num in nums:
            if num < 0:
                neg.append(num)
            else:
                pos.append(num)

        # Step 2: Square negative elements
        for i in range(len(neg)):
            neg[i] = neg[i] ** 2

        # Step 3: Reverse negative array
        neg.reverse()

        # Step 4: Square non-negative elements
        for i in range(len(pos)):
            pos[i] = pos[i] ** 2

        # Step 5: Merge both sorted arrays
        n = len(neg)
        m = len(pos)

        result = [0] * (n + m)

        i = 0
        j = 0
        index = 0

        while i < n and j < m:
            if neg[i] <= pos[j]:
                result[index] = neg[i]
                i += 1
            else:
                result[index] = pos[j]
                j += 1

            index += 1

        # Add remaining negative elements
        while i < n:
            result[index] = neg[i]
            i += 1
            index += 1

        # Add remaining non-negative elements
        while j < m:
            result[index] = pos[j]
            j += 1
            index += 1

        return result
```

## Dry Run

**Input:**
```python
nums = [-4, -1, 0, 3, 10]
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

---

# Approach 2: Two Pointers from Both Ends

This approach uses two pointers to find the largest square in each iteration.

Since the input array is sorted, the element with the largest absolute value must be at either the leftmost or rightmost position.

Instead of filling the result array from left to right, we fill it from **right to left**.

## Algorithm

1. Find the length of the input array and create a result array of the same size.

2. Initialize three pointers:
   - `left = 0` — points to the first element.
   - `right = n - 1` — points to the last element.
   - `position = n - 1` — points to the last position of the result array.

3. While `left <= right`:
   - Calculate the square of the left element.
   - Calculate the square of the right element.

4. Compare the two squares:
   - If the left square is greater, place it at `result[position]` and move `left` forward.
   - Otherwise, place the right square at `result[position]` and move `right` backward.

5. Decrease `position` after placing each square.

6. Continue until all elements are processed.

7. Return the result array.

## Python Solution

```python
class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        n = len(nums)
        result = [0] * n

        left = 0
        right = n - 1
        position = n - 1

        while left <= right:
            left_square = nums[left] ** 2
            right_square = nums[right] ** 2

            if left_square > right_square:
                result[position] = left_square
                left += 1
            else:
                result[position] = right_square
                right -= 1

            position -= 1

        return result
```

## Dry Run

**Input:**
```python
nums = [-4, -1, 0, 3, 10]
```

Initially:

```python
left = 0
right = 4
position = 4
result = [0, 0, 0, 0, 0]
```

| Iteration | Left Square | Right Square | Placed Value | Result |
|---|---:|---:|---:|---|
| 1 | 16 | 100 | 100 | `[0,0,0,0,100]` |
| 2 | 16 | 9 | 16 | `[0,0,0,16,100]` |
| 3 | 1 | 9 | 9 | `[0,0,9,16,100]` |
| 4 | 1 | 0 | 1 | `[0,1,9,16,100]` |
| 5 | 0 | 0 | 0 | `[0,1,9,16,100]` |

**Final result:**

```python
[0, 1, 9, 16, 100]
```

## Complexity Analysis

Let `n` be the number of elements in the input array.

| Complexity | Explanation |
|---|---|
| **Time: O(n)** | Each element is processed once. |
| **Space: O(n)** | A separate result array of size `n` is created. |

---

# Approach Comparison

| Feature | Approach 1: Split and Merge | Approach 2: Two Pointers |
|---|---|---|
| Main technique | Array splitting and merging | Two pointers |
| Extra arrays | `neg`, `pos`, `result` | `result` only |
| Time Complexity | O(n) | O(n) |
| Space Complexity | O(n) | O(n) |
| Implementation | More steps | Simpler and more efficient |
| Main concept | Merge two sorted arrays | Place the largest square first |

## Learning Note

Both approaches solve the problem in **O(n) time**.

The first approach helps practice array splitting, reversing, and merging sorted arrays.

The second approach is more space-efficient because it uses only one additional result array. It is a good example of how the two-pointer technique can eliminate unnecessary intermediate arrays.

