class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        prefix = []
        suffix = []
        pretarget = nums[0]
        suftarget = nums[-1]

        for i in range(1, len(nums)):
            prefix.append(pretarget)
            pretarget *= nums[i]

        for i in range(2, len(nums) + 1):
            suffix.append(suftarget)
            suftarget *= nums[-i]
        
        #print(prefix)
        #print(suffix)

        for i in range(len(nums)):
            if i == 0:
                output.append(suffix[-1])
            elif i == len(nums) - 1:
                output.append(prefix[-1])
            else:
                output.append(suffix[-1-i] * prefix[i-1])

        
        #print(output)
        return output