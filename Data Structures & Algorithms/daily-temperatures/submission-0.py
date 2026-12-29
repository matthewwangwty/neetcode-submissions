class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        stack = []

        for i, x in enumerate(temperatures):
            while stack and x > stack[-1][1]:
                index, temperature = stack.pop()
                result[index] = i - index
            stack.append((i, x))
        return result