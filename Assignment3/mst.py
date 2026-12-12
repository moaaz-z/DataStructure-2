import heapq

def prims(graph,start):
    seen=set()
    q=[]
    mst=[]
    totalcost=0
    seen.add(start)
    for neighbor,weight in graph[start]: #keeping it arranged as a min-heap, so the smallest item is always at index 0.
        heapq.heappush(q,(weight,start,neighbor))#Putting weight first means the heap always gives you the lowest-weight edge

    while q:
        weight,u,v=heapq.heappop(q)
        if v not in seen:
            seen.add(v)
            mst.append((u,v))
            totalcost+=weight
            for neighbor ,weight in  graph[v]:
                if neighbor not in seen:
                    heapq.heappush(q,(weight,v,neighbor))  

    return mst,totalcost