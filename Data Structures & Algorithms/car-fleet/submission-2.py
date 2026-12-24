class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        #time = distance/speed 
        #distance = target - position
        stack = []
        combined = []
        for i in range(len(position)):
            time = target-position[i]
            combined.append((position[i],(time/speed[i])))
        combined.sort()
        for pos, tim in reversed(combined):
            if stack and tim <= stack[-1]:
                continue
            stack.append(tim)
        return len(stack) 