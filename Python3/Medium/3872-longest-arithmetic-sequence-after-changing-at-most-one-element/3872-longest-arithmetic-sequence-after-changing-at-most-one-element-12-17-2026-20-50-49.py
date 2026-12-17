class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # left_len[i]: length of longest arithmetic subarray ending at i
        left_len = [1] * n
        left_len[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left_len[i] = left_len[i - 1] + 1
            else:
                left_len[i] = 2

        # right_len[i]: length of longest arithmetic subarray starting at i
        right_len = [1] * n
        right_len[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right_len[i] = right_len[i + 1] + 1
            else:
                right_len[i] = 2

        # Base case: changing at most one element can always extend
        # an existing arithmetic subarray by 1 (or leave it unchanged)
        ans = max(max(left_len), max(right_len))
        for i in range(n):
            if i > 0:
                ans = max(ans, left_len[i - 1] + 1)
            if i + 1 < n:
                ans = max(ans, right_len[i + 1] + 1)

        # Bridge case: replace nums[i] so left and right share common difference d
        for i in range(1, n - 1):
            diff = nums[i + 1] - nums[i - 1]
            if diff % 2 != 0:
                continue
            d = diff // 2

            # Left segment ending at i - 1 with step d
            if i - 2 >= 0 and nums[i - 1] - nums[i - 2] == d:
                l_count = left_len[i - 1]
            else:
                l_count = 1

            # Right segment starting at i + 1 with step d
            if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
                r_count = right_len[i + 1]
            else:
                r_count = 1

            # Total length = left valid run + replaced element nums[i] + right valid run
            ans = max(ans, l_count + 1 + r_count)

        return ans