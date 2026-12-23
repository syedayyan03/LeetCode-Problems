class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        dup_nums = {}
        for i in range(len(nums)):
            if nums[i] not in dup_nums:
                dup_nums[nums[i]] = i
            else:
                if abs(dup_nums[nums[i]] - i) <= k:
                    return True
                else:
                    dup_nums[nums[i]] = i
        return False
        