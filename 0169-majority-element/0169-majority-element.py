class Solution(object):
    def majorityElement(self, nums):
        freq = {}

        for val in nums:
            freq[val] = freq.get(val, 0) + 1

            if freq[val] > len(nums)//2:
                return val

        return -1
        