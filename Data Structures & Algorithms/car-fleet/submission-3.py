class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        cars = list(zip(position, speed))
        cars.sort(reverse=True)
        for pos, spd in cars:
            steps = (target - pos) / spd
            if stack and steps <= stack[-1][1]:
                continue
            stack.append([pos, steps])
        return len(stack)