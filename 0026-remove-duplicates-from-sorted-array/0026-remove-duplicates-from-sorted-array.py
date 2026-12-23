class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        i = 1
        while i < len(nums):
            if nums[i] == nums[i-1]:
                nums[i:] = nums[i+1:]
            else:
                i += 1

        return len(nums)