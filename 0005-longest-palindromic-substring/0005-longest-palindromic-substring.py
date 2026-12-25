class Solution:
    def longestPalindrome(self, s: str) -> str:
        i = 0
        arr = [s[0]]
        if len(s) == 1:
            return s 
        while i < len(s) - 1:
            j = i + 1
            maxSub = ""
            while j < len(s):
                if s[i] == s[j]:
                    sub = s[i : j + 1]
                    if sub == sub[::-1]: 
                        maxSub = sub
                j += 1
            i += 1
            arr.append(maxSub)
        return max(arr, key=len)  