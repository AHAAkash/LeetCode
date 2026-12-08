
class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()
        n = len(nums)

        closest_sum = nums[0] + nums[1] + nums[2]

        for i in range(n - 2):
            # Skip duplicate values for the first pointer
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left = i + 1
            right = n - 1

            while left < right:
                current_sum = nums[i] + nums[left] + nums[right]

                # Update the closest sum
                if abs(current_sum - target) < abs(closest_sum - target):
                    closest_sum = current_sum

                # Move pointers
                if current_sum < target:
                    left += 1

                elif current_sum > target:
                    right -= 1

                else:
                    return target

        return closest_sum
