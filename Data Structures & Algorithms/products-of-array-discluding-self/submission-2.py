class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix = [1] * n
        suffix = [1] * n


        for idx in range(1, len(nums)):
            prefix[idx] = prefix[idx-1] * nums[idx-1]

        for idx in range(len(nums)-2, -1, -1):
            suffix[idx] = suffix[idx+1] * nums[idx+1]
        
        arr = [0] * n
        for idx in range(n):
            arr[idx] = prefix[idx] * suffix[idx]
        
        return arr

        

