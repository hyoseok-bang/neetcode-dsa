class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:   
        stack = []
        idx = 0
        while idx < len(asteroids):
            # When collision condition is met
            if stack and stack[-1] > 0 and asteroids[idx] < 0:
                if stack[-1] + asteroids[idx] > 0:
                    idx += 1
                elif stack[-1] + asteroids[idx] < 0:
                    stack.pop()
                else:
                    stack.pop()
                    idx += 1
            else:
                stack.append(asteroids[idx])
                idx += 1
        
        return stack