class Solution(object):

  def longestConsecutive(self, nums):
    num_set = set(nums)
    largest = 0

    for num in num_set:
      if num - 1 not in num_set:
        x = num
        count = 1
        while x + 1 in num_set:
          count += 1
          x += 1
        largest = max(largest, count)

    return largest