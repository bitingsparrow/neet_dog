class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        islands_tracker_next:list[tuple[int, int]] = []

        for g_row in range(len(grid)):
            for g_col in range(len(grid[g_row])):
                if grid[g_row][g_col] == 0:
                    islands_tracker_next.append((g_row, g_col))

        grid_rows, grid_cols = len(grid), len(grid[0])
        distance = 0
        while islands_tracker_next:
            distance += 1
            islands_tracker = islands_tracker_next
            islands_tracker_next = []
            while islands_tracker:
                g_row, g_col = islands_tracker.pop()

                # left
                if g_col - 1 >= 0 and grid[g_row][g_col - 1] != -1:
                    self.update_distance_and_add_to_tracker(g_row, g_col - 1, grid[g_row][g_col - 1],
                                                            distance, grid, islands_tracker_next)

                # right
                if g_col + 1 < grid_cols and grid[g_row][g_col + 1] != -1:
                    self.update_distance_and_add_to_tracker(g_row, g_col + 1, grid[g_row][g_col + 1],
                                                            distance, grid, islands_tracker_next)

                # top
                if g_row - 1 >= 0 and grid[g_row - 1][g_col] != -1:
                    self.update_distance_and_add_to_tracker(g_row - 1, g_col, grid[g_row - 1][g_col],
                                                            distance, grid, islands_tracker_next)

                # bottom
                if g_row + 1 < grid_rows and grid[g_row + 1][g_col] != -1:
                    self.update_distance_and_add_to_tracker(g_row + 1, g_col, grid[g_row + 1][g_col],
                                                            distance, grid, islands_tracker_next)

    def update_distance_and_add_to_tracker(self, row, col, val, distance, grid, islands_tracker_next):
        if distance < val:  # will never replace 0 (treasure)
            grid[row][col] = distance
            islands_tracker_next.append((row, col))