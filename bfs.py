from collections import deque
graph = {
    'A': ['B','C','D'],
    'B': ['E','F'],
    'C': ['G','H'],
    'D': ['I'],
    'E': ['J','K'],
    'F': [],
    'G': ['L'],
    'H': [],
    'I': ['M'],
    'J': [],
    'K': ['N'],
    'L': [],
    'M': [],
    'N': []
}

def bfs(graph, start, goal):
    visited = set()          
    queue = deque([start]) # Queue to explore BFS level-by-level
    path = []                     

    while queue:
        node = queue.popleft()   
        if node not in visited:
            visited.add(node)     
            path.append(node)    

            if node == goal:  
                print("->".join(path))
                print(f"Goal node {goal} found!")
                return

            # Ensure the node exists in the graph before extending the queue
            if node in graph: #the neighbour of this node in the graph
                queue.extend(graph[node]) #level-wise neighbour addition

    print(f"Goal node {goal} not found.")

bfs(graph, 'A','D')
