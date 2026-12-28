class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        col, row = len(grid[0]), len(grid)
        visited = [[False] * col for _ in range(row)]
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        islands = 0

        def dfs(r: int, c: int):
            if (r >= row or r < 0 or c >= col or c < 0 or visited[r][c] or grid[r][c] == "0"):
                return
           
            visited[r][c] = True
            for dr, dc in directions:
                dfs(r + dr, c + dc)


        for row_index in range(row):
            for col_index in range(col):
                if (not visited[row_index][col_index]) and grid[row_index][col_index] == "1":
                    dfs(row_index, col_index)
                    islands = islands + 1

        return islands