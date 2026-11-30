class Solution:
    def longestArithSeqLength(self, nums: list[int]) -> int:
        n = len(nums)
        dp = [{} for _ in range(n)]
        ans = 2
        for j in range(n):
            for i in range(j):
                diff = nums[j] - nums[i]
                dp[j][diff] = dp[i].get(diff, 1) + 1
                ans = max(ans, dp[j][diff])
        return ans