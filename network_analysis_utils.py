"""
Network Analysis Helper Functions
This module contains all the core functions used in the assignment.
Can be imported into the Jupyter notebook or used standalone.
"""

import random
import math
from collections import defaultdict, deque


# ============= GRAPH REPRESENTATION =============

def create_adjacency_matrix(n_nodes, edge_list):
    """Create adjacency matrix from edge list."""
    adj_matrix = [[0 for _ in range(n_nodes)] for _ in range(n_nodes)]
    for u, v in edge_list:
        adj_matrix[u][v] = 1
        adj_matrix[v][u] = 1  # Undirected
    return adj_matrix


def create_adjacency_list(n_nodes, edge_list):
    """Create adjacency list from edge list."""
    adj_list = defaultdict(list)
    for u, v in edge_list:
        adj_list[u].append(v)
        adj_list[v].append(u)  # Undirected
    for i in range(n_nodes):
        if i not in adj_list:
            adj_list[i] = []
    return adj_list


# ============= BASIC METRICS =============

def compute_sparseness(n_nodes, n_edges):
    """Compute network sparseness and density."""
    max_edges = (n_nodes * (n_nodes - 1)) / 2
    density = n_edges / max_edges
    sparseness = 1 - density
    return sparseness, density, max_edges


def compute_average_degree(adj_list, n_nodes):
    """Compute average degree: <k> = 2E/N"""
    total_degree = sum(len(adj_list[node]) for node in range(n_nodes))
    return total_degree / n_nodes


# ============= DEGREE DISTRIBUTION =============

def compute_degree_distribution(adj_list, n_nodes):
    """Compute degree distribution."""
    degree_sequence = [len(adj_list[node]) for node in range(n_nodes)]
    degree_count = {}
    for degree in degree_sequence:
        degree_count[degree] = degree_count.get(degree, 0) + 1
    degree_dist = {d: count/n_nodes for d, count in degree_count.items()}
    return degree_sequence, degree_dist


# ============= BFS AND PATH METRICS =============

def bfs_distances(adj_list, source, n_nodes):
    """BFS to compute distances from source."""
    distances = {source: 0}
    queue = deque([source])
    
    while queue:
        current = queue.popleft()
        current_dist = distances[current]
        
        for neighbor in adj_list[current]:
            if neighbor not in distances:
                distances[neighbor] = current_dist + 1
                queue.append(neighbor)
    
    return distances


def bfs_complete(adj_list, source, n_nodes):
    """
    Complete BFS implementation.
    Returns: distances, parents, layers
    """
    distances = {source: 0}
    parents = {source: None}
    layers = defaultdict(list)
    layers[0] = [source]
    
    queue = deque([source])
    
    while queue:
        current = queue.popleft()
        current_dist = distances[current]
        
        for neighbor in adj_list[current]:
            if neighbor not in distances:
                distances[neighbor] = current_dist + 1
                parents[neighbor] = current
                layers[current_dist + 1].append(neighbor)
                queue.append(neighbor)
    
    return distances, parents, layers


def get_path(parents, source, target):
    """Reconstruct path from source to target."""
    if target not in parents:
        return None
    
    path = []
    current = target
    while current is not None:
        path.append(current)
        current = parents[current]
    
    path.reverse()
    return path


def compute_average_path_length(adj_list, n_nodes):
    """Compute average shortest path length."""
    total_distance = 0
    num_pairs = 0
    
    for source in range(n_nodes):
        distances = bfs_distances(adj_list, source, n_nodes)
        for target in range(source + 1, n_nodes):
            if target in distances:
                total_distance += distances[target]
                num_pairs += 1
    
    if num_pairs == 0:
        return 0, 0
    return total_distance / num_pairs, num_pairs


def compute_diameter(adj_list, n_nodes):
    """Compute network diameter."""
    max_distance = 0
    for source in range(n_nodes):
        distances = bfs_distances(adj_list, source, n_nodes)
        if distances:
            max_distance = max(max_distance, max(distances.values()))
    return max_distance


# ============= CLUSTERING COEFFICIENT =============

def compute_clustering_coefficient(adj_list, node):
    """Compute clustering coefficient for a node."""
    neighbors = adj_list[node]
    k = len(neighbors)
    
    if k < 2:
        return 0.0
    
    edges_between_neighbors = 0
    for i in range(len(neighbors)):
        for j in range(i + 1, len(neighbors)):
            if neighbors[j] in adj_list[neighbors[i]]:
                edges_between_neighbors += 1
    
    max_edges = (k * (k - 1)) / 2
    return edges_between_neighbors / max_edges


def compute_average_clustering_coefficient(adj_list, n_nodes):
    """Compute average clustering coefficient."""
    total = sum(compute_clustering_coefficient(adj_list, node) 
                for node in range(n_nodes))
    return total / n_nodes


# ============= DIRECTED GRAPHS =============

def create_directed_adjacency_list(n_nodes, edge_list):
    """Create adjacency lists for directed graph."""
    out_adj_list = defaultdict(list)
    in_adj_list = defaultdict(list)
    
    for u, v in edge_list:
        out_adj_list[u].append(v)
        in_adj_list[v].append(u)
    
    for i in range(n_nodes):
        if i not in out_adj_list:
            out_adj_list[i] = []
        if i not in in_adj_list:
            in_adj_list[i] = []
    
    return out_adj_list, in_adj_list


def compute_in_out_degrees(out_adj_list, in_adj_list, n_nodes):
    """Compute in-degree and out-degree."""
    in_degrees = [len(in_adj_list[node]) for node in range(n_nodes)]
    out_degrees = [len(out_adj_list[node]) for node in range(n_nodes)]
    return in_degrees, out_degrees


# ============= WEIGHTED NETWORKS =============

def create_weighted_adjacency_list(n_nodes, edge_list):
    """Create adjacency list for weighted graph."""
    adj_list = defaultdict(list)
    for u, v, w in edge_list:
        adj_list[u].append((v, w))
        adj_list[v].append((u, w))  # Undirected
    
    for i in range(n_nodes):
        if i not in adj_list:
            adj_list[i] = []
    return adj_list


def compute_weighted_degree(adj_list, node):
    """Weighted degree (strength) = sum of edge weights."""
    return sum(weight for neighbor, weight in adj_list[node])


def compute_weighted_clustering_coefficient(adj_list, node):
    """Weighted clustering coefficient."""
    neighbors = [n for n, w in adj_list[node]]
    k = len(neighbors)
    
    if k < 2:
        return 0.0
    
    weight_lookup = {n: w for n, w in adj_list[node]}
    
    weighted_sum = 0
    triangle_count = 0
    
    for i in range(len(neighbors)):
        for j in range(i + 1, len(neighbors)):
            ni = neighbors[i]
            nj = neighbors[j]
            
            w_ij = None
            for neighbor, weight in adj_list[ni]:
                if neighbor == nj:
                    w_ij = weight
                    break
            
            if w_ij is not None:
                w_i_ni = weight_lookup[ni]
                w_i_nj = weight_lookup[nj]
                weighted_sum += (w_i_ni * w_i_nj * w_ij) ** (1/3)
                triangle_count += 1
    
    if triangle_count == 0:
        return 0.0
    
    max_triangles = (k * (k - 1)) / 2
    return weighted_sum / max_triangles


# ============= RANDOM GRAPHS =============

def create_gilbert_random_graph(n_nodes, p):
    """Create Gilbert random graph G(n, p)."""
    edges = []
    for i in range(n_nodes):
        for j in range(i + 1, n_nodes):
            if random.random() < p:
                edges.append((i, j))
    return edges


def compute_edge_probability(n_nodes, n_edges):
    """Compute edge probability for Gilbert graph."""
    max_edges = (n_nodes * (n_nodes - 1)) / 2
    return n_edges / max_edges


# ============= NETWORK GENERATION =============

def create_sample_network(n_nodes=250, avg_degree=4):
    """Create a sample undirected network."""
    edges = []
    
    # Create connected network (spanning tree)
    for i in range(1, n_nodes):
        j = random.randint(0, i-1)
        edges.append((i, j))
    
    # Add more edges
    target_edges = (n_nodes * avg_degree) // 2
    attempts = 0
    max_attempts = target_edges * 10
    
    while len(edges) < target_edges and attempts < max_attempts:
        i = random.randint(0, n_nodes-1)
        j = random.randint(0, n_nodes-1)
        
        if i != j and (i, j) not in edges and (j, i) not in edges:
            edges.append((min(i, j), max(i, j)))
        
        attempts += 1
    
    return n_nodes, edges


def create_directed_network(n_nodes=200, avg_out_degree=3):
    """Create a sample directed network."""
    edges = []
    for i in range(n_nodes):
        num_out_edges = random.randint(1, avg_out_degree * 2)
        targets = random.sample(range(n_nodes), min(num_out_edges, n_nodes))
        
        for target in targets:
            if target != i:
                edges.append((i, target))
    
    return n_nodes, edges


def create_weighted_network(n_nodes=200, avg_degree=4):
    """Create a weighted network."""
    edges = []
    
    # Connected network
    for i in range(1, n_nodes):
        j = random.randint(0, i-1)
        weight = random.uniform(0.1, 1.0)
        edges.append((i, j, weight))
    
    # Add more edges
    target_edges = (n_nodes * avg_degree) // 2
    attempts = 0
    max_attempts = target_edges * 10
    
    existing_edges = set()
    for u, v, w in edges:
        existing_edges.add((min(u, v), max(u, v)))
    
    while len(edges) < target_edges and attempts < max_attempts:
        i = random.randint(0, n_nodes-1)
        j = random.randint(0, n_nodes-1)
        
        if i != j:
            edge_key = (min(i, j), max(i, j))
            if edge_key not in existing_edges:
                weight = random.uniform(0.1, 1.0)
                edges.append((i, j, weight))
                existing_edges.add(edge_key)
        
        attempts += 1
    
    return n_nodes, edges


if __name__ == "__main__":
    print("Network Analysis Helper Functions")
    print("Import this module to use the functions in your analysis.")
    
    # Example usage
    n, edges = create_sample_network(n_nodes=10, avg_degree=3)
    adj_list = create_adjacency_list(n, edges)
    
    print(f"\nExample network with {n} nodes and {len(edges)} edges")
    print(f"Average degree: {compute_average_degree(adj_list, n):.2f}")
    
    # BFS example
    distances, parents, layers = bfs_complete(adj_list, 0, n)
    print(f"\nBFS from node 0:")
    print(f"Distances: {dict(distances)}")
    print(f"Layers: {dict(layers)}")
