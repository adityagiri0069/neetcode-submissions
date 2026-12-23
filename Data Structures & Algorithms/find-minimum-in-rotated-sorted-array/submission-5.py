class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        res = nums[0]

        while l < r:
            m = (l + r) // 2
            if nums[m] < res:
                res = nums[m]

            if nums[m] >= nums[l]:
                l = m + 1
                if nums[l] < res:
                    res = nums[l]
            else:
                r = m - 1
                if nums[r] < res:
                    res = nums[r]

        return res