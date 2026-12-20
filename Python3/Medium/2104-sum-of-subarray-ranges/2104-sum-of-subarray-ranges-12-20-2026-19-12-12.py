class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        ans = 0
        for i in range(len(nums)):
            lo = hi = nums[i]
            for j in range(i + 1, len(nums)):
                lo = min(lo, nums[j])
                hi = max(hi, nums[j])
                ans += hi - lo

        return ans