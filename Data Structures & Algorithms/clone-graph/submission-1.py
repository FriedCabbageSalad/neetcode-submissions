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

        m = {}
        m[node.val] = Node(node.val)
        stack = []
        stack.append(node)

        while stack:
            curr = stack.pop()      
            for n in curr.neighbors:
                if n.val not in m:
                    stack.append(n)
                    m[n.val] = Node(n.val)
                m[curr.val].neighbors.append(m[n.val])
        
        return m[node.val]



