class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        pref = [1]*len(nums)
        suff = [1]*len(nums)
        ans =  [1]*len(nums)

        for i in range(1, len(nums)):
            pref[i] = pref[i-1] * nums[i-1]

        for j in range(len(nums)-2,-1,-1):
            suff[j] = suff[j+1] * nums[j+1]

        for x in range(len(ans)):
            ans[x] = suff[x] * pref[x]
            
        return ans