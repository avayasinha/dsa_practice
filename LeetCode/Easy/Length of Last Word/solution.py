class Solution(object):
    def lengthOfLastWord(self, s):
        s = s[::-1]
        s=s.strip()
        length = 0
        for i in s:
            if i.isalpha():
                length+=1
            if not i.isalpha():
                break
        return length
            