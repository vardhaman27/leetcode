class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        maxi = current = nums[0] 
        for i in range(1,len(nums)):
            current = max(nums[i],nums[i] + current)
            maxi = max(maxi, current)
        return maxi
