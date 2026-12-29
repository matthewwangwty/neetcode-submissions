class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l = 0
        r = len(numbers) - 1
        while l < r:
            ln, rn = numbers[l], numbers[r]

            if ln + rn > target:
                r -= 1
            elif ln + rn < target:
                l += 1
            else:
                return [l+1, r+1]
