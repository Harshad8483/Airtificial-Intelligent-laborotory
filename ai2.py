# ============================================================
# AI Assignment 2: A* (A-Star) Search Algorithm
# ============================================================
# THEORY:
# A* finds the shortest path from start to goal using:
#   f(n) = g(n) + h(n)
#   g(n) = actual cost from start to current node
#   h(n) = heuristic (estimated cost to goal)
# It uses a priority queue ordered by f(n).
# A* is complete and optimal when h(n) never overestimates.
# ============================================================
import heapq
import networkx as nx
import matplotlib.pyplot as plt

# Graph definition
graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('A', 1), ('C', 2), ('D', 5)],
    'C': [('A', 4), ('B', 2), ('D', 1), ('E', 5)],
    'D': [('B', 5), ('C', 1), ('E', 2)],
    'E': [('C', 5), ('D', 2)]
}

heuristic = {
    'A': 7,
    'B': 6,
    'C': 2,
    'D': 1,
    'E': 0
}

# ---------------- A* Algorithm ----------------
def a_star(graph, heuristic, start, goal):
    open_list = [(heuristic[start], 0, start, [start])]
    visited = set()

    while open_list:
        f, g, current, path = heapq.heappop(open_list)

        if current in visited:
            continue

        if current == goal:
            return path, g

        visited.add(current)

        for neighbour, weight in graph[current]:
            if neighbour not in visited:
                new_g = g + weight
                new_f = new_g + heuristic[neighbour]
                heapq.heappush(open_list, (new_f, new_g, neighbour, path + [neighbour]))

    return None, float('inf')

# ---------------- GRAPH VISUALIZATION ----------------
def draw_graph(graph, path=None):
    G = nx.Graph()

    # Add edges
    for node in graph:
        for neighbour, weight in graph[node]:
            G.add_edge(node, neighbour, weight=weight)

    pos = nx.spring_layout(G)  # layout

    # Draw nodes and edges
    nx.draw(G, pos, with_labels=True, node_size=2000, font_size=12)

    # Draw edge weights
    labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

    # Highlight shortest path
    if path:
        path_edges = list(zip(path, path[1:]))
        nx.draw_networkx_edges(
            G, pos,
            edgelist=path_edges,
            width=3
        )

    plt.title("A* Graph Visualization")
    plt.show()

# ---------------- MAIN ----------------
if __name__ == "__main__":
    start = 'A'
    goal = 'E'

    path, cost = a_star(graph, heuristic, start, goal)

    print("Optimal Path:", path)
    print("Total Cost:", cost)

    draw_graph(graph, path)