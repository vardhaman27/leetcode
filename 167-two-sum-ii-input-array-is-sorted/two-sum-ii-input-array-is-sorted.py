class Solution(object):
    def twoSum(self, numbers, target):

        num = set(numbers)
        l = 0
        r = 1

        while l < len(numbers) - 1:

            x = target - numbers[l]
            if x in num and r < len(numbers):
                if x == numbers[r]:
                    return [l+1, r+1]

                elif numbers[r] < x:
                    r += 1
                else:
                    l += 1
                    r = l + 1
            else:
                l += 1
                r = l + 1