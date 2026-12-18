class Solution:
    def maxArea(self, heights: List[int]) -> int:
        f_ht = 0
        l, r = 0, len(heights) - 1

        while l < r:
            ht = (r - l) * min(heights[r], heights[l])
            if f_ht < ht:
                f_ht = ht
            if heights[r] >= heights[l]:
                l += 1
            else:
                r -= 1
        return f_ht
        