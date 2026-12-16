class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        setNums = set(nums)
        longest = 0

        for i in setNums:
            if i - 1 not in setNums:
                value = 1
                while i + value in setNums:
                    value += 1
                longest = max(longest, value)
        return longest

            
        
        
            
        