class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        """Brute force recursion with Memorization"""
        m, n = len(obstacleGrid), len(obstacleGrid[0])
        cache = [[0] * n for _ in range(m)]

        def bfr(r, c):
            # if out of bounds or obstacle found
            if r >= m or c >= n or obstacleGrid[r][c] == 1:
                return 0
            # if the member is already in the cache
            if cache[r][c] > 0:
                return cache[r][c]            
            # if target found
            if r == m-1 and c == n-1:
                return 1
            
            cache[r][c] += bfr(r+1, c) + bfr(r, c+1)
            return cache[r][c]

        return bfr(0, 0)
        