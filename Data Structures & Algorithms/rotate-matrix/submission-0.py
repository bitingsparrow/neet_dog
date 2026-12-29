class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        self.rotate_edges(matrix, 0)

    def rotate_edges(self, matrix: list[list[int]], key: int) -> None:
        if key and len(matrix[key][key:-key]) <= 1:
            return

        if key == 0:
            edge_top = matrix[0].copy()
        else:
            edge_top = matrix[key][key:-key].copy()

        # rotate
        # move left to top
        for i in range(key, len(matrix) - key):
            matrix[key][len(matrix) - 1 - i] = matrix[i][key]

        # move bottom to left
        for i in range(key, len(matrix[0]) - key):
            matrix[i][key] = matrix[len(matrix) - 1 - key][i]

        # move right to bottom
        for i in range(key, len(matrix) - key):
            matrix[len(matrix) - 1 - key][i] = matrix[len(matrix) -1 -i][len(matrix) - 1 - key]

        # move top to right
        edge_top_idx = 0
        for i in range(key, len(matrix[0]) - key):
            matrix[i][len(matrix[0]) -1 -key] = edge_top[edge_top_idx]
            edge_top_idx += 1

        key += 1
        self.rotate_edges(matrix, key)
