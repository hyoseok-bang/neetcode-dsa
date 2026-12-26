class Solution:
    def simplifyPath(self, path: str) -> str:
        # Not iterate by characters, by directory or file names
        # Split path by '/'
        # Save only directory and filenames

        paths = path.split('/')  # O(n)
        stack = []
        for p in paths:  # O(n)
            if p == '..':
                if stack:
                    stack.pop()
            elif p in ['', '.']:
                continue
            else:
                stack.append(p)
        # '/'.join([])  # '/'
        # '/'.join(['a'])  # '/a'
        # '/'.join(['a', 'b'])  # '/a/b'
        return '/' + '/'.join(stack)  # O(n)
            