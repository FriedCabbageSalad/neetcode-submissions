"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        stack = []
        stack.append(node)
        visited = {node.val: Node(node.val)}
        while stack:
            curr = stack.pop()
            for n in curr.neighbors:
                if n.val not in visited:
                    visited[n.val] = Node(n.val)
                    stack.append(n)
                visited[curr.val].neighbors.append(visited[n.val])
        return visited[node.val]