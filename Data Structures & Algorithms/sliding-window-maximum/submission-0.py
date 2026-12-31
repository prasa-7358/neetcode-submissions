class Solution:
    def maxSlidingWindow(self, nums, k):

        ans = []

        for i in range(len(nums) - k + 1):

            window = nums[i:i+k]

            ans.append(max(window))

        return ans