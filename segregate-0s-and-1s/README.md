# Segregate 0s and 1s

**Platform:** GeeksforGeeks  
**Difficulty:** Easy  
**Topic:** Array, Two Pointers  
**Problem Status:** Solved

## Problem Statement

Given an array `arr[]` consisting of only `0`s and `1`s, modify the array in-place to segregate all `0`s onto the left side and all `1`s onto the right side.

The solution must modify the original array without using an additional array.

## Examples

**Example 1**

Input:
```python
arr = [0, 1, 0, 1, 0, 0, 1, 1, 1, 0]
```

Output:
```python
[0, 0, 0, 0, 0, 1, 1, 1, 1, 1]
```

Explanation: All zeros are moved to the left side, and all ones are moved to the right side.

**Example 2**

Input:
```python
arr = [1, 1]
```

Output:
```python
[1, 1]
```

Explanation: The array contains no zeros, so no modification is required.

## Approach: Two Pointers

We use two pointers to solve the problem efficiently.

- `left`: Starts from the beginning of the array.
- `right`: Starts from the end of the array.

### Algorithm

1. Initialize `left = 0`.
2. Initialize `right = len(arr) - 1`.
3. Continue while `left < right`.
4. If `arr[left] == 0`, move `left` forward.
5. If `arr[right] == 1`, move `right` backward.
6. Otherwise, swap `arr[left]` and `arr[right]`.
7. Move both pointers after swapping.

## Python Solution

```python
class Solution:
    def segregate0and1(self, arr):
        left = 0
        right = len(arr) - 1

        while left < right:
            if arr[left] == 0:
                left += 1

            elif arr[right] == 1:
                right -= 1

            else:
                arr[left], arr[right] = arr[right], arr[left]
                left += 1
                right -= 1
```

## Dry Run

Input:
```python
arr = [0, 1, 0, 1, 0, 0, 1, 1, 1, 0]
```

| Step | Left | Right | Action |
|---|---:|---:|---|
| 1 | 0 | 9 | Move left |
| 2 | 1 | 9 | Swap |
| 3 | 2 | 8 | Move left |
| 4 | 3 | 8 | Move right |
| 5 | 3 | 7 | Move right |
| 6 | 3 | 6 | Move right |
| 7 | 3 | 5 | Swap |

Final Output:
```python
[0, 0, 0, 0, 0, 1, 1, 1, 1, 1]
```

## Complexity Analysis

| Complexity | Value | Explanation |
|---|---|---|
| Time Complexity | O(n) | Each pointer traverses the array at most once. |
| Auxiliary Space | O(1) | No additional array or data structure is used. |

## Key Learnings

- Understanding the Two Pointers technique.
- Modifying arrays in-place.
- Performing element swapping.
- Optimizing time and space complexity.
- Using conditional pointer movements.

## Conclusion

The Two Pointers approach provides an efficient solution to segregate zeros and ones in an array.

It takes **O(n) time complexity** and **O(1) auxiliary space**, making it an optimal solution for this problem.

---

**Tags:** `#Python` `#DSA` `#Array` `#TwoPointers` `#GeeksforGeeks` `#ProblemSolving`
