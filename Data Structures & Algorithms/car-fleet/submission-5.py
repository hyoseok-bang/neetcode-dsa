class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # dist = [target - i for i in position]
        # step = [int(i / j) for i, j in zip(dist, speed)]
        # res = len(set(step))
        # print(dist)
        # print(step)
        # return res

        pair = [(p, s) for p, s in zip(position, speed)]
        pair.sort(reverse=True)
        stack = []
        for p, s in pair:  # Reverse Sorted Order
            stack.append((target - p) / s)
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()
        return len(stack)