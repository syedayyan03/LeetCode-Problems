class Solution:
    def helper(self, arr, start, end, target):
        if start > end:
            return start
        mid = start + (end - start)//2
        if arr[mid] == target:
            return mid
        elif target > arr[mid]:
            return self.helper(arr, mid+1, end, target)
        elif arr[mid] > target:
            return self.helper(arr, start, mid-1, target)
        return -1
    def searchInsert(self, nums: list[int], target: int) -> int:
        return self.helper(nums, 0, len(nums)-1, target)
        
        