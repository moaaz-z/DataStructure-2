def dfs(graph, start, destination):
    visited = set()
    path = []

    def visit(node):
        visited.add(node)
        path.append(node)
        if node == destination:
            return True
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                if visit(neighbor):
                    return True
        path.pop()  # dead end, backtrack
        return False

    return path if visit(start) else None


if __name__ == "__main__":
    graph = {
        'A': ['B', 'C'],
        'B': ['D', 'E'],
        'C': ['F'],
        'D': [],
        'E': ['F'],
        'F': [],
    }

    start = 'A'
    destination = 'F'

    path = dfs(graph, start, destination)
    if path:
        print("Destination reached:", destination)
        print("Path:", " -> ".join(path))
    else:
        print("Destination", destination, "is not reachable from", start)