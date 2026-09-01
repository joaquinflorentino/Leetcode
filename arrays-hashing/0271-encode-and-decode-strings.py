class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for string in strs:
            result += str(len(string)) + "#"
            result += string
        return result

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while i < len(s):
            strLength = ""
            result.append("")
            while s[i] != "#":
                strLength += s[i]
                i += 1
            for j in range(i + 1, i + 1 + int(strLength)):
                result[len(result) - 1] += s[j]
            i = i + 1 + int(strLength)
        return result