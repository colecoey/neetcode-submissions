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
        q = deque()
        q.append(src)
        while q:
            cur = q.popleft()
            visit.add(cur)
            if cur == dst:
                return True
            for n in self.graph[cur]:
                q.append(n)

        return False
            
