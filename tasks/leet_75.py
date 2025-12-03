from typing import List


class Solution:
    def sort_colors(self, nums: List[int]) -> None:
        left, cur, right = 0, 0, len(nums) - 1

        while cur <= right:
            cur_elem = nums[cur]

            match cur_elem:
                case 0:
                    nums[left], nums[cur] = 0, nums[left]
                    left += 1
                    cur += 1
                case 1:
                    cur += 1
                case 2:
                    nums[right], nums[cur] = 2, nums[right]
                    right -= 1

    def bubble_sort_colors(self, nums: List[int]) -> None:
        for i in range(len(nums)):
            flag = False
            for j in range(len(nums) - i - 1):
                if nums[j] > nums[j+1]:
                    nums[j], nums[j+1] = nums[j+1], nums[j]
                    flag = True
            if not flag:
                break
