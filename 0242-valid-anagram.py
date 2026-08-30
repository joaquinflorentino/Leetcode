class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        letterCounts = dict()
        for char in s:
            if char in letterCounts:
                letterCounts[char] += 1
            else:
                letterCounts[char] = 1
        for char in t:
            if char in letterCounts:
                letterCounts[char] -= 1
            else:
                return False
        for count in letterCounts.values():
            if count != 0:
                return False
        return True