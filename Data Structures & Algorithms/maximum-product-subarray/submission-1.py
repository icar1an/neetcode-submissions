class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        local_max = nums[0]
        local_min = nums[0]
        global_max = nums[0]

        for i in range(1, len(nums)):
            candidates = (nums[i], nums[i] * local_max, nums[i] * local_min)
            local_max, local_min = max(candidates), min(candidates)

            if local_max > global_max:
                global_max = local_max

                
        return global_max