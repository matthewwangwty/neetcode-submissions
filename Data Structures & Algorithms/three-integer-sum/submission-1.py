class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        print(nums)
        for anchor in range(len(nums)):
            l = anchor + 1
            r = len(nums) - 1
            while l < r:
                total = nums[anchor] + nums[l] + nums[r]
                if total == 0 and [nums[anchor], nums[l], nums[r]] not in res:
                    res.append([nums[anchor], nums[l], nums[r]])
                if total < 0:
                    l += 1
                else:
                    r -= 1
        return res