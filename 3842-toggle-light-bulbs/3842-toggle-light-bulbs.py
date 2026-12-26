class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        toggles = {}
        ans = []
        for i in range(len(bulbs)):
            if bulbs[i] not in toggles:
                toggles[bulbs[i]] = 1
            else:
                toggles[bulbs[i]] += 1
        for key, val in toggles.items():
            if val % 2 != 0:
                ans.append(key)
        ans.sort()
        return ans
