class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""

        i = 0
        for text in strs[1:]:
            i = 0
            while i < len(strs[0]) and i < len(text):
                if strs[0][i] != text[i]:
                    break
                i += 1

            strs[0] = strs[0][:i]

        return strs[0]