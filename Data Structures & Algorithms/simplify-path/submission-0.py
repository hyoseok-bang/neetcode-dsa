class Solution:
    def simplifyPath(self, path: str) -> str:
        # if path[0] != '/':
        #     return ""
        # idx = 0
        # stack = []
        # while idx < len(path):
        #     if not stack:
        #         stack.append(path[idx])
        #         idx += 1
        #         continue
        #     dots = ''
        #     while idx < len(path) and path[idx] == '.':
        #         dots += path[idx]
        #         idx += 1
        #     if len(dots) > 2:
        #         stack.append(dots)
        #         idx += 1
        #     elif dots == '..':
        #         prev_char = stack.pop()
        #         while stack:
        #             if prev_char != '/' and stack[-1] == '/':
        #                 stack.pop()
        #                 break
        #             prev_char = stack.pop()
        #     slashes = ''
        #     while idx < len(path) and path[idx] == '/':
        #         slashes += path[idx]
        #         idx += 1
        #     if len(slashes) > 1:
        #         stack.append('/')
        #     else:
        #         stack.append(slashes)
        #     stack.append(path[idx])
        #     idx += 1

        paths = path.split('/')
        # print(paths)
        stack = []
        for p in paths:
            # print(stack)
            if p == '..':
                if stack:
                    stack.pop()
            elif p in ['', '.']:
                continue
            else:
                stack.append(p)
        if not stack:
            res = '/'
        else:
            res = '/' + '/'.join(stack)
        return res
            