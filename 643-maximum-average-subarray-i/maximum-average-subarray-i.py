class Solution(object):
    def findMaxAverage(self, nums, k):
        total = 0
        for i in range(k):
            total += nums[i]
        ans = total

        for right in range(k, len(nums)):
            total = total + nums[right] - nums[right - k]
            ans = max(total,ans)
        return ans/float(k)