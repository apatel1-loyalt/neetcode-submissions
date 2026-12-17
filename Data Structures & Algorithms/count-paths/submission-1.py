class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # Recursion with memorization 
        cache = [[0] * n for i in range(m)]

        def recursion(r, c):
            # if out of bound
            if r >= m or c >= n:
                return 0

            # if in path check cache
            if cache[r][c] > 0:
                return cache[r][c] 
            
            # if reached the target
            if r == m-1 and c == n-1:
                return 1

            # if in path but not in cache
            cache[r][c] = recursion(r+1, c) + recursion(r, c+1)

            return cache[r][c]

        return recursion(0, 0)