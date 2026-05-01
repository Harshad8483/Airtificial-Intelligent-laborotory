# ============================================================
# AI Assignment 1: Depth First Search (DFS) and Breadth First Search (BFS)
# ============================================================
# THEORY:
# DFS - Goes deep into the graph before backtracking. Uses a Stack (LIFO).
# BFS - Explores all neighbours level by level. Uses a Queue (FIFO).
# Both visit every node in a graph.
# Time Complexity: O(V + E)  where V = vertices, E = edges
# ============================================================
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

# Graph
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

# ---------------- DFS ----------------
def dfs(graph, node, visited=None, order=None):
    if visited is None:
        visited = set()
    if order is None:
        order = []

    visited.add(node)
    order.append(node)

    for neighbour in graph[node]:
        if neighbour not in visited:
            dfs(graph, neighbour, visited, order)

    return order

# ---------------- BFS ----------------
def bfs(graph, start):
    visited = set([start])
    queue = deque([start])
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)

        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)

    return order

# -------- BFS SHORTEST PATH ----------
def bfs_shortest_path(graph, start, goal):
    visited = set([start])
    queue = deque([[start]])

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node == goal:
            return path

        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(path + [neighbour])

    return None

# -------- GRAPH VISUALIZATION --------
def draw_graph(graph, bfs_path=None):
    G = nx.Graph()

    # Add edges
    for node in graph:
        for neighbour in graph[node]:
            G.add_edge(node, neighbour)

    pos = nx.spring_layout(G)

    # Draw full graph
    nx.draw(G, pos, with_labels=True, node_size=2000, font_size=12)

    # Highlight shortest path
    if bfs_path:
        edges = list(zip(bfs_path, bfs_path[1:]))
        nx.draw_networkx_edges(G, pos, edgelist=edges, width=3)

    plt.title("DFS / BFS Graph Visualization")
    plt.show()

# ---------------- MAIN ----------------
if __name__ == "__main__":
    print("Graph:", graph)

    dfs_order = dfs(graph, 'A')
    print("\nDFS Traversal:", dfs_order)

    bfs_order = bfs(graph, 'A')
    print("\nBFS Traversal:", bfs_order)

    path = bfs_shortest_path(graph, 'A', 'F')
    print("\nShortest Path A → F:", " -> ".join(path))

    draw_graph(graph, path)