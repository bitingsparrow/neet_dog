class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        island_stamper = 0
        island_counter = 0
        g_row_len, g_col_len = len(grid), len(grid[0])

        for i in range(len(grid)):
            island_stamper -= 1
            while True:
                contiguous_detected = False
                island_deque: deque[tuple[int, int]] = deque(tuple())

                for j in range(len(grid[0])):
                    if grid[i][j] == "0" and contiguous_detected:
                        break
                    elif grid[i][j] == "1":
                        contiguous_detected = True
                        grid[i][j] = str(island_stamper)
                        island_deque.append((i, j))

                if contiguous_detected:
                    island_counter += 1

                while island_deque:
                    g_row, g_col = island_deque.popleft()
                    if g_row - 1 > -1 and grid[g_row - 1][g_col] == "1":  # top
                        grid[g_row - 1][g_col] = str(island_stamper)
                        island_deque.append((g_row - 1, g_col))

                    if g_col - 1 > -1 and grid[g_row][g_col - 1] == "1":  # left
                        grid[g_row][g_col - 1] = str(island_stamper)
                        island_deque.append((g_row, g_col - 1))

                    if g_col + 1 < g_col_len and grid[g_row][g_col + 1] == "1":  # right
                        grid[g_row][g_col + 1] = str(island_stamper)
                        island_deque.append((g_row, g_col + 1))

                    if g_row + 1 < g_row_len and grid[g_row + 1][g_col] == "1":  # bottom
                        grid[g_row + 1][g_col] = str(island_stamper)
                        island_deque.append((g_row + 1, g_col))

                if j == len(grid[0]) - 1:
                    break

        return island_counter
