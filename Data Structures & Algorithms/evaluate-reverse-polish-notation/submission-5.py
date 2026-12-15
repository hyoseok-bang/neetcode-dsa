class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = ["+", "-", "*", "/"]
        stack = []
        for i in range(len(tokens)):
            # print(stack)
            if tokens[i] in operators:
                oprnd1 = stack.pop()
                oprnd2 = stack.pop()
                # print(oprnd1, oprnd2)
                if tokens[i] == "+":
                    res = oprnd1 + oprnd2
                elif tokens[i] == "-":
                    res = oprnd2 - oprnd1
                elif tokens[i] == "*":
                    res = oprnd1 * oprnd2
                else:
                    res = int(oprnd2 / oprnd1)
                stack.append(res)
            else:
                stack.append(int(tokens[i]))
        return stack[0]