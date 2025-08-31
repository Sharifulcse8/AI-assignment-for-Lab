import heapq
    
graph={
    'S':[('A',40),('R',80),('F',99)],
    'A':[('P',70)],
    'R':[('P',97)],
    'F':[('B',211)],
    'P':[('B',101)]
}

def UCS(graph, start, goal):
     visited=set()
     pq=[(0,start,[start])]
     print("The path is: ")
    
     while pq:
         (cost, node, path)=heapq.heappop(pq)
         if node==goal:
             print("->".join(path))
             print("Goal Found!->",node, " with the cost: ",cost)
             return
         
         if node not in visited:
             visited.add(node)
             for neighbour, edge_cost in graph[node]:
                 if neighbour not in visited:
                     heapq.heappush(pq,(cost+edge_cost, neighbour, path + [neighbour])) # we concatenate the neighbour node with path
     print("Goal not found")
               

UCS(graph, 'S', 'B')              
        