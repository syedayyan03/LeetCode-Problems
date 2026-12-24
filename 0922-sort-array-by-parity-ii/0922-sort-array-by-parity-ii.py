class Solution:
    def sortArrayByParityII(self, nums: list[int]) -> list[int]:
        ans = [0]*len(nums)
        evepos = 0
        oddpos = 1
        for num in nums:
            if num % 2 == 0:
                ans[evepos] = num
                evepos += 2
            else:
                ans[oddpos] = num
                oddpos += 2
        return ans
            
        