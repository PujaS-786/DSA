class Solution(object):
    def rob(self, nums):
        n = len(nums)

        if(n==1):
            return nums[0]

        prev1 = nums[0]
        prev2 = max(nums[0], nums[1])
        result = prev2

        for i in range(2, n):
            result = max(prev2, prev1 + nums[i])
            prev1 = prev2
            prev2 = result

        return result


