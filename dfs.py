
graph={
    'A':['B','C','D'],
    'B':['E','F'],
    'C':['F','G'],
    'D':[],
    'E':['H','I'],
    'F':['J'],
    'G':[],
    'H':[],
    'I':[],
    'J':[]
}
visited=[]
def DFS(graph, start, goal):
    visited.append(start)
    stack=[(start,[start])]
    print("The path is: ")
    
    while stack:
        (node, path)=stack.pop()
        if node==goal:
             print("->".join(path))
             print("Goal Found!->",node)
             return
         
        for neighbour in reversed(graph[node]):
            if neighbour not in visited:
                stack.append((neighbour, path +[neighbour]))
    print("Goal not Found!")
             
  
DFS(graph,'A','D')      