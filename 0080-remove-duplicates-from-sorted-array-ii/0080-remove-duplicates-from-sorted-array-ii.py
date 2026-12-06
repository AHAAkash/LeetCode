class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        n = len(nums)
        i=0

        for j in range (n):
            if i<2 or nums[j] != nums[i-2]:
                nums[i] = nums[j]
                i+=1
        
        return i
        