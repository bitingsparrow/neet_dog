class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        self.rotate_edges(matrix, 0)

    def rotate_edges(self, matrix: list[list[int]], layer: int) -> None:
        if layer and len(matrix[layer][layer:-layer]) <= 1:
            return

        if layer == 0:
            edge_top = matrix[0].copy()
        else:
            edge_top = matrix[layer][layer:-layer].copy()

        # rotate in the order that replaced elements are themselves not used for copying 
        # move left to top
        for i in range(layer, len(matrix) - layer):
            matrix[layer][len(matrix) - 1 - i] = matrix[i][layer]

        # move bottom to left
        for i in range(layer, len(matrix[0]) - layer):
            matrix[i][layer] = matrix[len(matrix) - 1 - layer][i]

        # move right to bottom
        for i in range(layer, len(matrix) - layer):
            matrix[len(matrix) - 1 - layer][i] = matrix[len(matrix) - 1 - i][len(matrix) - 1 - layer]

        # move top to right
        edge_top_idx = 0
        for i in range(layer, len(matrix[0]) - layer):
            matrix[i][len(matrix[0]) - 1 - layer] = edge_top[edge_top_idx]
            edge_top_idx += 1

        layer += 1
        self.rotate_edges(matrix, layer)
