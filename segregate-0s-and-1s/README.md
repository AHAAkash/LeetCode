# Segregate 0s and 1s

**Platform:** GeeksforGeeks  
**Difficulty:** Easy  
**Topic:** Array, Two Pointers  
**Status:** Solved

## Problem Link

[Segregate 0s and 1s – GeeksforGeeks](https://www.geeksforgeeks.org/problems/segregate-0s-and-1s5106/1)

## Problem Statement

Given an array `arr[]` consisting of only `0`s and `1`s, modify the array in-place to segregate all `0`s onto the left side and all `1`s onto the right side.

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

**Example 2**

Input:
```python
arr = [1, 1]
```

Output:
```python
[1, 1]
```

## Approach: Two Pointers

We use two pointers:

- `left`: Starts from the beginning of the array.
- `right`: Starts from the end of the array.

### Algorithm

1. Initialize `left = 0`.
2. Initialize `right = len(arr) - 1`.
3. Continue while `left < right`.
4. If `arr[left] == 0`, move `left` forward.
5. If `arr[right] == 1`, move `right` backward.
6. Otherwise, swap the elements at `left` and `right`.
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

## Complexity Analysis

| Complexity | Value |
|---|---|
| Time Complexity | O(n) |
| Auxiliary Space | O(1) |

## Key Learnings

- Two Pointers technique
- In-place array modification
- Element swapping
- Time and space complexity optimization

## Conclusion

The Two Pointers approach efficiently segregates zeros and ones without using an additional array.

**Time Complexity:** O(n)  
**Auxiliary Space:** O(1)

---

**Tags:** `#Python` `#DSA` `#Array` `#TwoPointers` `#GeeksforGeeks` `#ProblemSolving`
