class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = [list(pair) for pair in zip(position, speed)]
        cars = sorted(cars, reverse = True)
        stack = []
        for car in cars:
            time = (target - car[0]) / car[1]
            if not stack or time > stack[-1]:
                stack.append(time)
        
        return len(stack)