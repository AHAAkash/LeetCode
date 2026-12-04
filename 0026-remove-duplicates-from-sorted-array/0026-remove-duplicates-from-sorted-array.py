class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        i=0
        j=1

        while j < len(nums):
            if nums[j] == nums[j-1]:
                j+=1
                continue
            # Now comes to the unique value
            nums[i+1] = nums[j]
            i+=1
            j+=1
        return i+1
        