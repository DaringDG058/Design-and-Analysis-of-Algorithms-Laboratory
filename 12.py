import random
import time
import matplotlib.pyplot as plt

# --- PART 1: THE CORE ALGORITHM ---
class Graph:
    def __init__(self, n):
        self.V = n
        self.capacity = [[0] * n for _ in range(n)]

    def add_edge(self, u, v, w):
        self.capacity[u][v] += w

def dfs(graph, u, sink, visited, path_flow):
    # Base Case: We reached the city! Return the bottleneck flow.
    if u == sink: 
        return path_flow
    
    visited[u] = True
    
    for v in range(graph.V):
        # If unvisited and the pipe has room...
        if not visited[v] and graph.capacity[u][v] > 0:
            
            # Recursively dive deeper to find the bottleneck down this path
            bottleneck = min(path_flow, graph.capacity[u][v])
            flow = dfs(graph, v, sink, visited, bottleneck)
            
            # If we successfully found a flow to the city, update pipes!
            if flow > 0:
                graph.capacity[u][v] -= flow # Subtract forward
                graph.capacity[v][u] += flow # Add reverse
                return flow
                
    return 0 # No path found

def maxFlow(graph, source, sink):
    total_flow = 0
    
    # Keep sending water until DFS can't find any more paths
    while True:
        visited = [False] * graph.V
        flow = dfs(graph, source, sink, visited, float('inf'))
        
        if flow == 0: 
            break
            
        total_flow += flow
        
    return total_flow

# --- PART 2: GRAPHING TEMPLATE (Time Complexity) ---
sizes = []
times = []

# Keep sizes small (50 to 300)
for j in range(50, 300, 50):
    g = Graph(j)
    
    for _ in range(j * 2):
        u = random.randint(0, j - 2)
        v = random.randint(1, j - 1)
        if u != v:
            w = random.randint(1, 20)
            g.add_edge(u, v, w)

    start = time.time()
    maxFlow(g, 0, j - 1) 
    end = time.time()
    
    sizes.append(j)            
    times.append(end - start)  

# --- PART 3: TEXT VALIDATION ---
g = Graph(6)
edges = [
    (0,1,16), (0,2,13), (1,2,10), (2,1,4), (1,3,12),
    (2,4,14), (3,2,9), (4,3,7), (3,5,20), (4,5,4)
]

print(f"Pipelines built (Start, End, Capacity): {edges}")

for u, v, w in edges:
    g.add_edge(u, v, w)

result = maxFlow(g, 0, 5)

print(f"Maximum water flow from source to sink: {result}")

# --- PART 4: SHOW THE GRAPH ---
plt.plot(sizes, times, marker='o')
plt.xlabel('Number of Nodes (N)')
plt.ylabel('Time Taken (Seconds)')
plt.title('Maximum Flow Time Complexity')
plt.show()