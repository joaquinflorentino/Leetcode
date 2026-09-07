class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i = 0
        j = len(heights) - 1
        maxHeight = 0
        while i < j:
            height =  (j - i) * min(heights[i], heights[j])
            if height > maxHeight:
                maxHeight = height
            if heights[i] > heights[j]:
                j -= 1
            elif heights[j] > heights[i]:
                i += 1
            else:
                i += 1
                j -= 1
        return maxHeight