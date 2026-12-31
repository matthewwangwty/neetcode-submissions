class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        amax = 0
        while l < r:
            short = min(heights[l], heights[r])
            a = short * (r - l)
            if a > amax:
                amax = a
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        return amax