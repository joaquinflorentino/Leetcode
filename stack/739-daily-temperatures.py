class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        tempStack = []
        for i in range(len(temperatures)):
            if len(tempStack) > 0:
                j = len(tempStack) - 1
                while j >= 0 and temperatures[i] > temperatures[tempStack[j]]:
                    res[tempStack[j]] = i - tempStack[j]
                    tempStack.pop()
                    j -= 1
            tempStack.append(i)
        return res