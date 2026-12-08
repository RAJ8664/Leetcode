class Solution:
    def minStepsToTarget(self, grid: list[list[int]], target: list[int]) -> int:

        n, m = len(grid), len(grid[0])

        dist = [[10 ** 9 for _ in range(m)] for _ in range(n)]

        q = []
        for i in range(n):
            for j in range(m):
                if i == 0 or i == n - 1 or j == 0 or j == m - 1:
                    # This is the boundary cell
                    up, right, down, left = ((grid[i][j] >> 0) & 1), ((grid[i][j] >> 1) & 1), ((grid[i][j] >> 2) & 1), ((grid[i][j] >> 3) & 1)

                    if i == 0:
                        if up > 0:
                            dist[i][j] = 1
                            q.append((i, j))

                    if j == 0:
                        if left > 0:
                            dist[i][j] = 1
                            q.append((i, j))
                    
                    if i == n - 1:
                        if down > 0:
                            dist[i][j] = 1
                            q.append((i, j))

                    if j == m - 1:
                        if right > 0:
                            dist[i][j] = 1
                            q.append((i, j)) 

        dir = [(1, 0), (-1, 0), (0, -1), (0, 1)]
        while len(q) > 0:
            curr_row, curr_col = q.pop(0)

            for dx, dy in dir:
                new_row, new_col = curr_row + dx, curr_col + dy
                if new_row >= 0 and new_col >= 0 and new_row < n and new_col < m:
                    # First Check if this row is reachable from the parent row
                    up, right, down, left = ((grid[curr_row][curr_col] >> 0) & 1), ((grid[curr_row][curr_col] >> 1) & 1), ((grid[curr_row][curr_col] >> 2) & 1), ((grid[curr_row][curr_col] >> 3) & 1)
                    
                    if dx == 1 and dy == 0:
                        # Down
                        if down > 0:
                            if dist[new_row][new_col] > dist[curr_row][curr_col] + 1:
                                dist[new_row][new_col] = dist[curr_row][curr_col] + 1
                                q.append((new_row, new_col))

                    if dx == -1 and dy == 0:
                        # Up
                        if up > 0:
                            if dist[new_row][new_col] > dist[curr_row][curr_col] + 1:
                                dist[new_row][new_col] = dist[curr_row][curr_col] + 1
                                q.append((new_row, new_col))
                            
                    if dx == 0 and dy == -1:
                        # Left
                        if left > 0:
                            if dist[new_row][new_col] > dist[curr_row][curr_col] + 1:
                                dist[new_row][new_col] = dist[curr_row][curr_col] + 1
                                q.append((new_row, new_col))

                    if dx == 0 and dy == 1:
                        # Right
                        if right > 0:
                            if dist[new_row][new_col] > dist[curr_row][curr_col] + 1:
                                dist[new_row][new_col] = dist[curr_row][curr_col] + 1
                                q.append((new_row, new_col))


        if dist[target[0]][target[1]] == 10 ** 9:
            return -1
        return dist[target[0]][target[1]]