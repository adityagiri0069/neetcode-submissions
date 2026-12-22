class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict_nums = {}
        for n in range(len(nums)):
           need = target - nums[n]
           if need in dict_nums.keys():
                return [dict_nums[need], n]
           else:
                dict_nums[nums[n]] = n
        