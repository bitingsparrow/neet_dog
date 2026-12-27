class Node:
    def __init__(self, val: int = None, next_node: "Node" = None, next_min: "Node" = None):
        self.val = val
        self.next_node = next_node
        self.next_min = next_min

class MinStack:
    def __init__(self, top: Node = None, min_val: Node = None):
        self.top_node = top
        self.min_val_node = min_val

    def push(self, val: int) -> None:
        if self.top_node is not None:
            node = Node(val)
            node.next_node = self.top_node
            self.top_node = node

            if val <= self.min_val_node.val:
                node.next_min = self.min_val_node
                self.min_val_node = node
            else:
                prev_min_node, next_min_node = self.min_val_node, self.min_val_node
                while next_min_node and val > next_min_node.val:
                    prev_min_node = next_min_node
                    next_min_node = next_min_node.next_min

                prev_min_node.next_min = node
                node.next_min = next_min_node

        else:
            self.top_node = Node(val)
            self.min_val_node = self.top_node

    def pop(self) -> None:
        if self.top_node == self.min_val_node:
            self.min_val_node = self.min_val_node.next_min
        else:
            prev_min_node, next_min_node = self.min_val_node, self.min_val_node
            while next_min_node and self.top_node is not next_min_node:
                prev_min_node = next_min_node
                next_min_node = next_min_node.next_min
            prev_min_node.next_min = next_min_node.next_min

        self.top_node = self.top_node.next_node

    def top(self) -> int:
        return self.top_node.val

    def getMin(self) -> int:
        return self.min_val_node.val
