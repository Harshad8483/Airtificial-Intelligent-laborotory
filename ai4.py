# ============================================================
# AI Assignment 4: Constraint Satisfaction Problem (CSP)
# ============================================================
# THEORY:
# A CSP consists of:
#   Variables  - things to assign values to
#   Domains    - allowed values for each variable
#   Constraints- rules that must be satisfied
#
# Example: Map Coloring (Australia)
#   Color each state so no two neighbouring states share a color.
#   Variables : WA, NT, SA, Q, NSW, V, T
#   Domain    : {Red, Green, Blue}
#   Constraint: Adjacent states must have different colors
#
# Solution method: Backtracking Search / queens algorithm 
# ============================================================
import networkx as nx
import matplotlib.pyplot as plt

# Variables and neighbours
variables = ['WA', 'NT', 'SA', 'Q', 'NSW', 'V', 'T']

neighbours = {
    'WA' : ['NT', 'SA'],
    'NT' : ['WA', 'SA', 'Q'],
    'SA' : ['WA', 'NT', 'Q', 'NSW', 'V'],
    'Q'  : ['NT', 'SA', 'NSW'],
    'NSW': ['Q', 'SA', 'V'],
    'V'  : ['SA', 'NSW'],
    'T'  : []
}

colors = ['Red', 'Green', 'Blue']
domains = {v: colors[:] for v in variables}

# ---------------- VALID CHECK ----------------
def is_valid(var, color, assignment):
    for nb in neighbours[var]:
        if nb in assignment and assignment[nb] == color:
            return False
    return True

# ---------------- BACKTRACKING ----------------
def backtrack(assignment):
    if len(assignment) == len(variables):
        return assignment

    var = next(v for v in variables if v not in assignment)

    for color in domains[var]:
        if is_valid(var, color, assignment):
            assignment[var] = color
            result = backtrack(assignment)
            if result:
                return result
            del assignment[var]

    return None

# ---------------- GRAPH DRAW ----------------
def draw_map(solution):
    G = nx.Graph()

    # Add edges
    for state in neighbours:
        for nb in neighbours[state]:
            G.add_edge(state, nb)

    pos = nx.spring_layout(G)

    # Convert color names to matplotlib colors
    color_map = []
    for node in G.nodes():
        if solution[node] == 'Red':
            color_map.append('red')
        elif solution[node] == 'Green':
            color_map.append('green')
        else:
            color_map.append('blue')

    nx.draw(G, pos, with_labels=True,
            node_color=color_map,
            node_size=2000,
            font_size=12)

    plt.title("CSP Map Coloring (Australia)")
    plt.show()

# ---------------- MAIN ----------------
if __name__ == "__main__":
    print("CSP: Map Coloring (Australia)")

    solution = backtrack({})

    print("\nSolution:")
    if solution:
        for state, color in solution.items():
            print(f"{state} = {color}")

        draw_map(solution)

        # Constraint check
        valid = all(
            solution[v] != solution[nb]
            for v in variables
            for nb in neighbours[v]
            if nb in solution
        )
        print("\nAll constraints satisfied:", valid)
    else:
        print("No solution found.")