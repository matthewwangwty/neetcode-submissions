class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        nums = []
        for char in tokens:
            if char == "+":
                a = int(nums.pop())
                b = int(nums.pop())
                nums.append(a+b)
            elif char == "-":
                a = int(nums.pop())
                b = int(nums.pop())
                nums.append(b-a)
            elif char == "*":
                a = int(nums.pop())
                b = int(nums.pop())
                nums.append(a*b)
            elif char == "/":
                a = int(nums.pop())
                b = int(nums.pop())
                nums.append(int(b/a))
            else:
                nums.append(int(char))
        return nums[0]