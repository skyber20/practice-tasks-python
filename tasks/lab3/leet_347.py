from typing import List


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mn, mx = min(nums), max(nums)

        if mn == mx:
            return [nums[0]]

        counts = [0] * (mx - mn + 1)
        for i in nums:
            counts[i - mn] += 1

        nums_and_cnt = []
        for i, cnt in enumerate(counts, start=0):
            if cnt:
                nums_and_cnt.append([i + mn, cnt])

        most_frequent = sorted(nums_and_cnt, key=lambda x: x[1])

        return [i[0] for i in most_frequent[-k:]]

    def topKFrequent2(self, nums: List[int], k: int) -> List[int]:
        mn, mx = min(nums), max(nums)

        if mn == mx:
            return [nums[0]]

        counts = [0] * (mx - mn + 1)
        for i in nums:
            counts[i - mn] += 1

        most_frequent = []
        while k != 0:
            ind = counts.index(max(counts))
            most_frequent.append(ind + mn)
            counts[ind] = 0
            k -= 1

        return most_frequent
