class Solution:
    def simplifyPath(self, path: str) -> str:
        # Not iterate by characters, by directory or file names
        # Split path by '/'
        # Save only directory and filenames

        paths = path.split('/')
        stack = []
        for p in paths:
            if p == '..':
                if stack:
                    stack.pop()
            elif p in ['', '.']:
                continue
            else:
                stack.append(p)
        # if not stack:
        #     res = '/'
        # else:
        #     res = '/' + '/'.join(stack)
        return '/' + '/'.join(stack)
            