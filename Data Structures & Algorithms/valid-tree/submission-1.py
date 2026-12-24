class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # for a valid tree there should be no loops, no islands

        # build graph
        graph: dict[int, list[int]] = {}
        for i in range(n):
            graph[i] = []
        for edge in edges:
            graph[edge[0]].append(edge[1])
            graph[edge[1]].append(edge[0])

        visited: dict[int, bool] = {}
        nodes_next: list[int] = [0] # seed node 0, start traversal from here

        # check for loops
        while nodes_next:
            nodes_current = nodes_next
            nodes_next = []
            for node in nodes_current:
                if node not in visited:
                    visited[node] = True
                else:
                    return False

                # remove the "back edge" of the bi-directional edge so cycles can be tracked using visited
                for edge_node in graph[node]:
                    graph[edge_node].remove(node)

                nodes_next.extend(graph[node])

        # check for islands
        for node, edges in enumerate(graph):
            if node not in visited:
                return False

        return True
