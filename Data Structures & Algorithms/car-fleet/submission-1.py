class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        cars = sorted(zip(position, speed), reverse = True)
        for pos, speed in cars:
            time = (target - pos)/speed
            if stack and time <= stack[-1]:
                continue
            else:
                stack.append(time)
        return len(stack)