class Solution:
    def secondHighest(self, s: str) -> int:
        ans = []
        for char in s:
            if char.isdigit() and int(char) not in ans:
                ans.append(int(char))
        ans.sort()
        if len(ans) < 2:
            return -1
        return ans[-2]
