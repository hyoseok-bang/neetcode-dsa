class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:   
        stack = []
        stack.append(asteroids[0])
        idx = 1
        while idx < len(asteroids):
            if not stack:
                stack.append(asteroids[idx])
                idx += 1
                continue
            # When collision condition is met
            if stack[-1] > 0 and asteroids[idx] < 0:
                if abs(stack[-1]) > abs(asteroids[idx]):
                    idx += 1
                elif abs(stack[-1]) < abs(asteroids[idx]):
                    stack.pop()
                    # stack.append(asteroids[idx])
                    # idx += 1
                else:
                    stack.pop()
                    idx += 1
            else:
                stack.append(asteroids[idx])
                idx += 1
        
        return stack

