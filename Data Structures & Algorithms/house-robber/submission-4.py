class Solution:
    def rob(self, nums: List[int]) -> int:
        cache = {}
        cache[0] = nums[0]

        def dp(i):
            if i < 0:
                return 0

            if i == 0:
                return cache[0]

            if i in cache:
                return cache[i]

            cache[i] = max(dp(i-1), nums[i] + dp(i-2))
            return cache[i]

        
        return dp(len(nums)-1)