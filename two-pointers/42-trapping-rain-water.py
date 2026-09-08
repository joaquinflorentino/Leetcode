class Solution:
    def trap(self, height: List[int]) -> int:
        maxLeft = []
        currentMaxLeft = 0
        for i in range(len(height)):
            currentMaxLeft = max(currentMaxLeft, height[i])
            maxLeft.append(currentMaxLeft)
        maxRight = []
        currentMaxRight = 0
        water = 0
        for i in range(len(height) - 1, -1, -1):
            currentMaxRight = max(currentMaxRight, height[i])
            water += min(maxLeft[i], currentMaxRight) - height[i]
        return water