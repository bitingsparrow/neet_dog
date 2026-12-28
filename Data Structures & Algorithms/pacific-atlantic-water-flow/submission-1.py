class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        reached_pacific = [[False] * len(heights[0]) for _ in range(len(heights))]
        reached_atlantic = [[False] * len(heights[0]) for _ in range(len(heights))]

        it_has_reached_both_coasts = lambda x : (reached_pacific[x[0]][x[1]] and reached_atlantic[x[0]][x[1]])

        def mark_reached_both_coasts(x: tuple[int, int]) -> None:
            mark_reached_pacific(x)
            mark_reached_atlantic(x)

        def mark_reached_pacific(x: tuple[int, int]) -> None:
            nonlocal reached_pacific
            reached_pacific[x[0]][x[1]] = True

        def mark_reached_atlantic(x: tuple[int, int]) -> None:
            nonlocal reached_atlantic
            reached_atlantic[x[0]][x[1]] = True

        def can_flow_from_node_to_target(x: tuple[int, int], y: tuple[int, int]) -> bool:
            return heights[x[0]][x[1]] >= heights[y[0]][y[1]]

        for i in range (len(heights)):
            for j in range (len(heights[0])):
                marquee_tup = (i, j)
                if not it_has_reached_both_coasts(marquee_tup):
                    nodes_tups_next = [(i, j)]
                    visited = set(nodes_tups_next)
                    while nodes_tups_next:
                        nodes_tups_current = nodes_tups_next
                        nodes_tups_next = []
                        for node_tup in nodes_tups_current:

                            # top
                            target_tuple = (node_tup[0] - 1, node_tup[1])
                            if target_tuple[0] >= 0:
                                if can_flow_from_node_to_target(node_tup, target_tuple):
                                    if it_has_reached_both_coasts(target_tuple):
                                        mark_reached_both_coasts(marquee_tup)
                                        nodes_tups_next = []
                                        break
                                    elif target_tuple not in visited:
                                        nodes_tups_next.append(target_tuple)
                                        visited.add(target_tuple)
                            else:
                                # node_tup[0] - 1 < 0:
                                # top of node is the pacific, mark reached_pacific
                                mark_reached_pacific(marquee_tup)

                            # left
                            target_tuple = (node_tup[0], node_tup[1] - 1)
                            if target_tuple[1] >= 0:
                                if can_flow_from_node_to_target(node_tup, target_tuple):
                                    if it_has_reached_both_coasts(target_tuple):
                                        mark_reached_both_coasts(marquee_tup)
                                        nodes_tups_next = []
                                        break
                                    elif target_tuple not in visited:
                                        nodes_tups_next.append(target_tuple)
                                        visited.add(target_tuple)
                            else:
                                # node_tup[1] - 1 < 0:
                                # left of node is the pacific, mark reached_pacific
                                mark_reached_pacific(marquee_tup)

                            # bottom
                            target_tuple = (node_tup[0] + 1, node_tup[1])
                            if target_tuple[0] < len(heights):
                                if can_flow_from_node_to_target(node_tup, target_tuple):
                                    if it_has_reached_both_coasts(target_tuple):
                                        mark_reached_both_coasts(marquee_tup)
                                        nodes_tups_next = []
                                        break
                                    elif target_tuple not in visited:
                                        nodes_tups_next.append(target_tuple)
                                        visited.add(target_tuple)
                            else:
                                # node_tup[0] + 1 == len(heights):
                                # bottom of node is the atlantic, mark reached_atlantic
                                mark_reached_atlantic(marquee_tup)

                            # right
                            target_tuple = (node_tup[0], node_tup[1] + 1)
                            if target_tuple[1] < len(heights[0]):
                                if can_flow_from_node_to_target(node_tup, target_tuple):
                                    if it_has_reached_both_coasts(target_tuple):
                                        mark_reached_both_coasts(marquee_tup)
                                        nodes_tups_next = []
                                        break
                                    elif target_tuple not in visited:
                                        nodes_tups_next.append(target_tuple)
                                        visited.add(target_tuple)
                            else:
                                # node_tup[1] + 1 == len(heights[0]):
                                # right of node is the atlantic, mark reached_atlantic
                                mark_reached_atlantic(marquee_tup)

                            if it_has_reached_both_coasts(marquee_tup):
                                break



        reached_both_coasts: list[list[int]] = []
        for i in range(len(heights)):
            for j in range(len(heights[0])):
                if it_has_reached_both_coasts((i, j)):
                    reached_both_coasts.append([i, j])

        return reached_both_coasts
