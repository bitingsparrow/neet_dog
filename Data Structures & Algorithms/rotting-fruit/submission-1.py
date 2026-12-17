class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rotten: deque[deque[tuple[int, int]]] = deque(deque(tuple()))

        minute_deq: deque[tuple[int, int]] = deque(tuple())
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    minute_deq.append((i, j))

        rotten.append(minute_deq)

        counter = -1
        g_row_len, g_col_len = len(grid), len(grid[0])

        while rotten:
            counter += 1
            minute_deq = rotten.popleft() # this is the initial rotten fruit deque to run through for neighbors
            minute_deq_next: deque[tuple[int, int]] = deque(tuple()) # next minute's rotten fruit

            while minute_deq:
                g_row, g_col = minute_deq.popleft()
                if g_row - 1 > -1 and grid[g_row - 1][g_col] == 1:        # top
                    grid[g_row - 1][g_col] = 2
                    minute_deq_next.append((g_row - 1, g_col))
                if g_col - 1 > -1 and grid[g_row][g_col - 1] == 1:       # left
                    grid[g_row][g_col - 1] = 2
                    minute_deq_next.append((g_row, g_col - 1))
                if g_col + 1 < g_col_len and grid[g_row][g_col + 1] == 1:   # right
                    grid[g_row][g_col + 1] = 2
                    minute_deq_next.append((g_row, g_col + 1))
                if g_row + 1 < g_row_len and grid[g_row + 1][g_col] == 1:   # bottom
                    grid[g_row + 1][g_col] = 2
                    minute_deq_next.append((g_row + 1, g_col))
            if minute_deq_next:
                rotten.appendleft(minute_deq_next)

        unreached = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    unreached += 1

        if unreached > 0:
            return -1

        return counter
