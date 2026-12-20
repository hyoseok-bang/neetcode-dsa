class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        res = 0
        for i in operations:
            if i == '+':
                sums = stack[-1] + stack[-2]
                stack.append(sums)
                res += sums
            elif i == 'D':
                doubled = stack[-1] * 2
                stack.append(doubled)
                res += doubled
            elif i == 'C':
                canceled = stack.pop()
                res -= canceled
            else:
                res += int(i)
                stack.append(int(i))
        return res