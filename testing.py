my_graph = {
    'A': [('B', 3), ('D', 1)],
    'B': [('A', 3), ('C', 4)],
    'C': [('B', 4), ('D', 7)],
    'D': [('A', 1), ('C', 7)]
}

def shortest_path(graph, start,target=''):
    #list the nodes to be visited
    unvisited = list(graph)

    #Create the dictionaire containing the lists for the shortest paths 
    paths = {node : [] for node in graph}
    paths[start].append(start)
    #create the dictionaire containing the distances to the neighbor nodes 
    distances = {node:0 if node == start else float('inf') for node in graph}
    
    while unvisited:
        current = min(unvisited,key=distances.get)
        for node, distance in graph[current]:
            if distance + distances[current] < distances[node]:
                distances[node] = distance + distances[current]
                
            else:
                paths[node].extend(paths[current])
            paths[node].append(current)
        unvisited.remove(current)
    
    targets_to_print = [target] if target else graph
    for node in targets_to_print:
        if node == start:
            continue
        print(f'\n{start}-{node} distance: {distances[node]} \n paths: {"->".join(paths[node])}')
shortest_path(my_graph, 'A')
"fully completed nowwwwww!!!!!!!!!!!!!!!!!!!"

