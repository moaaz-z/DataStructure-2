graph = {
    'A': {'B':2 , 'C':6},
    'B': {'A':2, 'C':9, 'D':5},
    'C': {'A':6, 'B':9 , 'D': 8},
    'D': {'B':5, 'C':8}
}


def find_shortes_path(graph , start , goal):
    distance ={node: float('inf')for node in graph} ##init each node with infinity
    distance[start]=0
    prev={}
    unvisited = set(graph)##all graph is unvisited

    while unvisited:
        node = min(unvisited , key = distance.get)##get min diustance with key ref
        unvisited.remove(node)
        for neighbour , weight in graph[node].items() :
            new_distance = distance[node] + weight
            if new_distance < distance[neighbour] :
                distance[neighbour] = new_distance
                prev[neighbour]=node

    path=[goal]
    while path[-1] != start:
      path.append(prev[path[-1]])
    return path[::-1] , distance[goal]


print(find_shortes_path(graph,'A','C')) 