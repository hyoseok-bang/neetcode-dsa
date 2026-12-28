class Solution:
    def __init__(self):
        self.idx = 0
    
    def helper(self, s):
        res = ''
        k = 0
        while self.idx < len(s):
            c = s[self.idx]
            if c.isdigit():
                k = k * 10 + int(c)
            elif c == '[':
                self.idx += 1
                res += k * self.helper(s)
                k = 0
            elif c == ']':
                return res
            else:
                res += c
            self.idx += 1
        return res

    def decodeString(self, s: str) -> str:
        return self.helper(s)
        