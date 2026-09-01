class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numCounts = {}

        for num in nums:
            if num in numCounts:
                numCounts[num] += 1
            else:
                numCounts[num] = 1

        sortedNumCounts = dict(sorted(numCounts.items(), key=lambda item: item[1]))
        return list(sortedNumCounts)[len(numCounts)-k : len(numCounts)]