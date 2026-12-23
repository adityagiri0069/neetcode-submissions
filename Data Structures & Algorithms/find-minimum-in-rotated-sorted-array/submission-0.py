class Solution:
    def findMin(self, nums: List[int]) -> int:
        min = nums[0]
        for n in range(1, len(nums)):
            if nums[n] < min:
                min = nums[n]
        return min