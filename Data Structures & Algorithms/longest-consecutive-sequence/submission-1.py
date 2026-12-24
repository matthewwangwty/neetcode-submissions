class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        snums = set(nums)
        maxlength = 1
        for num in snums:
            if (num-1) not in snums:
                length = 1
                while (num + length) in snums:
                    length += 1
                if length > maxlength:
                    maxlength = length
        return maxlength