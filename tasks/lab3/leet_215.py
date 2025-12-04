from typing import List


class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        mn, mx = min(nums), max(nums)

        if mn == mx:
            return nums[0]

        counts = [0] * (mx - mn + 1)
        for i in nums:
            counts[i - mn] += 1

        sm_cnt = 0
        for j in range(len(counts) - 1, -1, -1):
            sm_cnt += counts[j]
            if sm_cnt >= k:
                return mn + j
