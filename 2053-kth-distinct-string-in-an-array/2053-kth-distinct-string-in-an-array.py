class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        chars = {}
        for i in range(len(arr)):
            if arr[i] not in chars:
                chars[arr[i]] = 1
            else:
                chars[arr[i]] += 1
        ans = []
        for key, val in chars.items():
            if val == 1:
                ans.append(key)
        if len(ans) < k:
            return ""
        else:
            return ans[k-1]

        

        