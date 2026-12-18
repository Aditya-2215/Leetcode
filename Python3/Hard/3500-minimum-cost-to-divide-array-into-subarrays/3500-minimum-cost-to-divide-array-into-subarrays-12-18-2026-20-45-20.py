class Solution:
    def minimumCost(
        self, nums: List[int], cost: List[int], k: int
    ) -> int:

        n = len(nums)
        prefix_nums = [0] * (n + 1)
        prefix_cost = [0] * (n + 1)

        for i in range(n):
            prefix_nums[i + 1] = prefix_nums[i] + nums[i]
            prefix_cost[i + 1] = prefix_cost[i] + cost[i]

        dp = [float("inf")] * (n + 1)
        dp[0] = 0

        total_cost = prefix_cost[n]

        for i in range(1, n + 1):
            for j in range(i):

                subarray_cost = (
                    prefix_cost[i] - prefix_cost[j]
                )

                remaining_cost = (
                    total_cost - prefix_cost[j]
                )

                current_cost = (
                    dp[j]
                    + prefix_nums[i] * subarray_cost
                    + k * remaining_cost
                )

                dp[i] = min(dp[i], current_cost)

        return dp[n]