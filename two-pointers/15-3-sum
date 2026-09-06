class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []
        for n in range(len(nums) - 2):
            if n != 0:
                if nums[n] == nums[n-1]:
                    continue
            i = n + 1
            j = len(nums) - 1
            while i < j:
                numSum = nums[i] + nums[j] + nums[n]
                if numSum > 0:
                    j -= 1
                elif numSum < 0:
                    i += 1
                else:
                    result.append([nums[n], nums[i], nums[j]])
                    i += 1
                    j -= 1
                    while i < j and nums[i] == nums[i-1]:
                        i += 1
                    while i < j and nums[j] == nums[j+1]:
                        j -= 1
        return result