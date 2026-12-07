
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
