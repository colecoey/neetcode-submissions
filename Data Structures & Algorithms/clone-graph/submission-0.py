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
        clone = {}

        def dfs(node):
            if node in clone:
                return clone[node]
            newNode = Node(node.val)
            clone[node] = newNode
            for neighbor in node.neighbors:
                clone[node].neighbors.append(dfs(neighbor))

            return newNode

        return dfs(node)
        