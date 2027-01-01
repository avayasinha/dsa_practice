class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        freq = [0] * 26
        for ch in magazine:
            freq[ord(ch) - 97] += 1
        for ch in ransomNote:
            idx = ord(ch) - 97
            if freq[idx] == 0:
                return False
            freq[idx] -= 1
        return True

        