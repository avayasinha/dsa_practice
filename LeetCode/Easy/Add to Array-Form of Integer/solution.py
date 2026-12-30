class Solution(object):
    def addToArrayForm(self, num, k):
        result = 0
        for d in num:
            result = result * 10 + d
        result = result + k
        array = [int(ch) for ch in str(abs(result))]
        return array