# ============================================================
# AI Assignment 3: Greedy Best-First Search Algorithm
# ============================================================
# THEORY:
# Greedy Best-First Search always expands the node that looks
# closest to the goal using only the heuristic h(n).
#   f(n) = h(n)   (ignores actual cost g(n), unlike A*)
# It is fast but NOT always optimal.
# ============================================================
import heapq
import networkx as nx
import matplotlib.pyplot as plt

# Graph
graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('A', 1), ('C', 2), ('D', 5)],
    'C': [('A', 4), ('B', 2), ('D', 1), ('E', 5)],
    'D': [('B', 5), ('C', 1), ('E', 2)],
    'E': [('C', 5), ('D', 2)]
}

# Heuristic
heuristic = {
    'A': 7,
    'B': 6,
    'C': 2,
    'D': 1,
    'E': 0
}

# ---------------- GREEDY SEARCH ----------------
def greedy_search(graph, heuristic, start, goal):
    open_list = [(heuristic[start], start, [start])]
    visited = set()

    print("\nStep  Node   h(n)   Path")
    print("-" * 40)
    step = 1

    while open_list:
        h, current, path = heapq.heappop(open_list)

        if current in visited:
            continue

        print(f"  {step:<4} {current:<6} {h:<6} {' -> '.join(path)}")
        step += 1

        if current == goal:
            # calculate actual cost
            cost = 0
            for i in range(len(path) - 1):
                for nb, w in graph[path[i]]:
                    if nb == path[i+1]:
                        cost += w

            print("\nGoal reached!")
            print("Path found  :", ' -> '.join(path))
            print("Actual cost :", cost)
            return path

        visited.add(current)

        for neighbour, _ in graph[current]:
            if neighbour not in visited:
                heapq.heappush(open_list, (heuristic[neighbour], neighbour, path + [neighbour]))

    return None

# ---------------- GRAPH DRAW ----------------
def draw_graph(graph, path=None):
    G = nx.Graph()

    # Add edges with weights
    for node in graph:
        for neighbour, weight in graph[node]:
            G.add_edge(node, neighbour, weight=weight)

    pos = nx.spring_layout(G)

    # Draw graph
    nx.draw(G, pos, with_labels=True, node_size=2000, font_size=12)

    # Draw weights
    labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

    # Highlight greedy path
    if path:
        edges = list(zip(path, path[1:]))
        nx.draw_networkx_edges(G, pos, edgelist=edges, width=3)

    plt.title("Greedy Best-First Search Visualization")
    plt.show()

# ---------------- MAIN ----------------
if __name__ == "__main__":
    print("Greedy Best-First Search")

    path = greedy_search(graph, heuristic, start='A', goal='E')

    if path:
        draw_graph(graph, path)

    print("\nNOTE: Greedy uses ONLY heuristic → may give non-optimal path.")