import heapq
##Time complexity: O(E log V)
##Space complexity: O(V + E)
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
<<<<<<< HEAD
    unvisited = set(graph)##all graph is unvisited

    while unvisited:
        node = min(unvisited , key = distance.get)##get min diustance with key ref
        unvisited.remove(node)
=======
    q = [(0 , start)]

    while q:
        d , node = heapq.heappop(q)
        if d > distance[node]:
            continue
>>>>>>> 7ec3315b6cddf5691c921e288f9338ed4df4b3b8
        for neighbour , weight in graph[node].items() :
            new_distance = distance[node] + weight
            if new_distance < distance[neighbour] :
                distance[neighbour] = new_distance
                prev[neighbour]=node
                heapq.heappush(q , (new_distance , neighbour))

    path=[goal]
    while path[-1] != start:
      path.append(prev[path[-1]])
    return path[::-1] , distance[goal]


print(find_shortes_path(graph,'A','C')) 