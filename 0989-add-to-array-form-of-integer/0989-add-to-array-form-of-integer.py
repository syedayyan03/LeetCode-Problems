class Solution:
    def addToArrayForm(self, num: list[int], k: int) -> list[int]:
        number = 0
        for i in range(len(num)):
            number = num[i] + number * 10
        ans = number + k
        ansArr = []
        while(ans != 0):
            ansArr.append(ans % 10)
            ans //= 10
        rev = ansArr[::-1]
        return rev


        