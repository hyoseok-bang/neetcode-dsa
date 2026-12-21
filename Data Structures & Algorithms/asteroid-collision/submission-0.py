class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        # Iterate elements in asteroids
        # Push items in stack if it survives
        # Survival condition
        # - Compare the item with stack[-1], while stack:
        # - if stack[-1] > 0 and asteroids[i] < 0:
        # -     
        n = len(asteroids)
        j = -1

        for a in asteroids:
            while j >= 0 and asteroids[j] > 0 and a < 0:
                if asteroids[j] > abs(a):
                    a = 0
                    break
                elif asteroids[j] == abs(a):
                    j -= 1
                    a = 0
                    break
                else:
                    j -= 1
            if a:
                j += 1
                asteroids[j] = a

        return asteroids[:j + 1]