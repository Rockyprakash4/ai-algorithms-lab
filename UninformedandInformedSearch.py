
#Uninformed and Informed Search Algorithms for Navigation
import math
import networkx as nx

# 1. Create a road network graph
G = nx.Graph()

# Add road distances (weights in km)
edges = [
    ("Coimbatore", "Tiruppur", 55),
    ("Coimbatore", "Ooty", 85),
    ("Tiruppur", "Palani", 105),
    ("Tiruppur", "Oddanchatram", 120),
    ("Palani", "Oddanchatram", 30),
    ("Palani", "Madurai", 120),
    ("Oddanchatram", "Madurai", 90),
    ("Ooty", "Palani", 160)
]
G.add_weighted_edges_from(edges)

# Estimated 2D coordinates (x, y) for Euclidean distance heuristic in A*
city_coords = {
    "Coimbatore": (11.0168, 76.9558),
    "Tiruppur": (11.1085, 77.3411),
    "Ooty": (11.4102, 76.6950),
    "Palani": (10.4500, 77.5200),
    "Oddanchatram": (10.4833, 77.7500),
    "Madurai": (9.9252, 78.1198)
}

# Heuristic function for A* (Euclidean straight-line approximation in km)
def heuristic_dist(u, v):
    pos1 = city_coords.get(u, (0, 0))
    pos2 = city_coords.get(v, (0, 0))
    # Approximation: 1 degree latitude/longitude ~ 111 km
    return math.sqrt((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2) * 111

# Display available cities
print("Available Cities:", ", ".join(G.nodes()))

# Accept user inputs
source = input("\nEnter Source: ").strip().title()
destination = input("Enter Destination: ").strip().title()

if source not in G or destination not in G:
    print("Invalid city name entered!")
else:
    # 1. BFS (Fewest Hops)
    bfs_path = nx.shortest_path(G, source=source, target=destination)

    # 2. DFS (First Valid Path found by depth traversal)
    dfs_paths_gen = nx.all_simple_paths(G, source=source, target=destination)
    dfs_path = next(dfs_paths_gen)

    # 3. Uniform Cost Search (Lowest weight / Dijkstra)
    ucs_path = nx.shortest_path(G, source=source, target=destination, weight="weight")
    ucs_cost = nx.path_weight(G, ucs_path, weight="weight")

    # 4. A* Search (Heuristic + Weight)
    astar_path = nx.astar_path(G, source=source, target=destination, heuristic=heuristic_dist, weight="weight")
    astar_cost = nx.path_weight(G, astar_path, weight="weight")

    # Display comparison
    print("\n" + "=" * 45)
    print("           SEARCH RESULTS COMPARISON         ")
    print("=" * 45)
    print(f"BFS Path (Fewest Hops)   : {' -> '.join(bfs_path)} (Hops: {len(bfs_path)-1})")
    print(f"DFS Path (Deep Traversal): {' -> '.join(dfs_path)} (Hops: {len(dfs_path)-1})")
    print(f"UCS Path (Optimal Cost)  : {' -> '.join(ucs_path)} | Total Distance: {ucs_cost} km")
    print(f"A* Path (Heuristic + Cost): {' -> '.join(astar_path)} | Total Distance: {astar_cost} km")
    print("=" * 45)