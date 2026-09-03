class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        leftProduct = 1
        for i in range(len(nums)):
            if i == 0:
                output.append(1)
            else:
                leftProduct *= nums[i-1]
                output.append(leftProduct)
        rightProduct = 1
        for i in range(len(nums) - 1, -1, -1):
            if i != len(nums) - 1:
                rightProduct *= nums[i+1]
                output[i] = output[i] * rightProduct
        return output