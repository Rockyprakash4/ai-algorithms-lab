import networkx as nx

# Create road map
G = nx.Graph()

G.add_weighted_edges_from([
    ("Coimbatore", "Tiruppur", 55),
    ("Coimbatore", "Ooty", 85),
    ("Tiruppur", "Palani", 105),
    ("Tiruppur", "Oddanchatram", 120),
    ("Palani", "Oddanchatram", 30),
    ("Palani", "Madurai", 120),
    ("Oddanchatram", "Madurai", 90),
    ("Ooty", "Palani", 160)
])

# Display cities
print("Available Cities:")
print("Coimbatore, Tiruppur, Palani, Oddanchatram, Ooty, Madurai")

# Get input
source = input("\nEnter Source: ").title()
destination = input("Enter Destination: ").title()

# BFS
bfs = nx.shortest_path(G, source, destination)

# DFS
dfs = list(nx.dfs_preorder_nodes(G, source))
dfs = dfs[:dfs.index(destination) + 1]

# Uniform Cost Search
ucs = nx.shortest_path(
    G, source, destination, weight="weight"
)

# A* Search
astar = nx.astar_path(
    G, source, destination
)

# Display results
print("\n--- SEARCH RESULTS ---")

print("\nBFS:")
print(" -> ".join(bfs))

print("\nDFS:")
print(" -> ".join(dfs))

print("\nUniform Cost Search:")
print(" -> ".join(ucs))

print("\nA* Search:")
print(" -> ".join(astar))

# Distance
print("\n--- DISTANCE ---")

print("UCS Distance:",
      nx.path_weight(G, ucs, weight="weight"), "km")

print("A* Distance:",
      nx.path_weight(G, astar, weight="weight"), "km")