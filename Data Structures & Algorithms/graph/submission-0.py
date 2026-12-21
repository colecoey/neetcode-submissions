class Graph:
    
    def __init__(self):
        self.graph = {}

    def addEdge(self, src: int, dst: int) -> None:
        if src not in self.graph:
            self.graph[src] = []
        if dst not in self.graph:
            self.graph[dst] = []
        self.graph[src].append(dst)

    def removeEdge(self, src: int, dst: int) -> bool:
        if src in self.graph and dst in self.graph and dst in self.graph[src]:
            self.graph[src].remove(dst)
            return True
        return False

    def hasPath(self, src: int, dst: int) -> bool:
        if src not in self.graph:
            return False
        visit = set()
        def dfs(src, dst):
            if src in visit:
                return False
            if src == dst:
                return True

            neighbors = self.graph[src]
            visit.add(src)
            for n in neighbors:
                if dfs(n, dst):
                    return True

            return False
        return dfs(src, dst)
            
