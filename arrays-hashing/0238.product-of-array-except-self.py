class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = []
        for i in range(len(nums)):
            productOfAll = 1
            for j in range(len(nums)):
                if j != i:
                    productOfAll *= nums[j]
            result.append(productOfAll)
        return result