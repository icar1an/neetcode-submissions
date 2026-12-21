class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        cache = {}

        def dp(i):

            if i in cache:
                return cache[i]

            best = 1
            for j in range(i):
                if nums[j] < nums[i]:
                    best = max(best, dp(j) + 1)
            
            cache[i] = best
            return best
    

        return max(dp(i) for i in range(len(nums)))

        