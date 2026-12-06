class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        i = 0
        output = []
        window = []
        heapq.heapify_max(window)

        while i < len(nums):
            heapq.heappush_max(window, (nums[i], i))
            while window[0][1] <= (i - k):
                heapq.heappop_max(window)
            if i >= k-1:
                output.append(window[0][0])
            i += 1


        return output