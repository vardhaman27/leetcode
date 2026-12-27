class Solution:
    def minMoves2(self, nums: list[int]) -> int:
        nums.sort()
        n = len(nums)
        mid = nums[n//2]
        r = 0
        for i in range(n//2):
            r += mid - nums[i]
            r += nums[n-i-1] - mid
        return r
