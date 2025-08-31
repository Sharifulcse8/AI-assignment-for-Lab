graph = {
    'A': ['B','C','D'],
    'B': ['E','F'],
    'C': ['F'],
    'D': ['G'],
    'E': [],
    'F': [],
    'G': []
}

def DFS(currentNode, goal, maxdepth, path):
    path.append(currentNode)
    if currentNode == goal:
        return True, path

    if maxdepth <= 0:
        if path:
         path.pop()  # backtrack
         return False, path

    for neighbour in graph.get(currentNode, []):
        found, new_path = DFS(neighbour, goal, maxdepth-1, path)
        if found:
            return True, new_path
    return False, path

def IDS (currentNode, goal, maxdepth):
    for i in range(maxdepth):
        found, path=DFS(currentNode, goal, i, []) #[] initially path is empty
        if found:
            print("The path is: ")
            print("->".join(path))
            print("Goal Found->",goal)
            return
    print("Goal not Found!")

IDS('A','F',3)