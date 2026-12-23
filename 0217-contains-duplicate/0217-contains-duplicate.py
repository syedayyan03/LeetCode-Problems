class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        dup_nums = {}
        for i in range(len(nums)):
            if nums[i] not in dup_nums:
                dup_nums[nums[i]] = 1
            else:
                return True
        return False
        