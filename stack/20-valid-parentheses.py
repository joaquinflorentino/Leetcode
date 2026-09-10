class Solution:
    def isValid(self, s: str) -> bool:
        openCount = 0
        openParantheses = ["(", "{", "["]
        closedParantheses = [")", "}", "]"]
        paranthesesDict = dict(zip(closedParantheses, openParantheses))
        stack = []
        for char in s:
            if char in closedParantheses:
                if len(stack) > 0:
                    pop = stack.pop()
                    if pop != paranthesesDict[char]:
                        return False
                    openCount -= 1
                else:
                    return False
            else:
                stack.append(char)
                openCount += 1
        if openCount == 0:
            return True
        return False