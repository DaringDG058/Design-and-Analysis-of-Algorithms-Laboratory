import random
import time
import matplotlib.pyplot as plt
import heapq # TWEAK: We need this library for the Priority Queue!

# --- PART 1: THE CORE ALGORITHM ---
class Graph:
    def __init__(self, n):
        self.V = n
        self.adj = [[] for _ in range(n)]

    def add_edge(self, u, v, w):
        self.adj[u].append((v, w))
        self.adj[v].append((u, w)) # Undirected graph (2-way street)

def dijkstra(graph, src):
    # Set all distances to infinity, except the starting node (0)
    dist = [float('inf')] * graph.V
    dist[src] = 0

    # Start the priority queue with our source node
    pq = []
    heapq.heappush(pq, (0, src))

    while pq:
        # Pop the intersection with the absolute shortest known distance
        current_dist, u = heapq.heappop(pq)

        # If we already found a faster way to this intersection, skip it
        if current_dist > dist[u]:
            continue

        # Look at all connected neighboring intersections
        for v, w in graph.adj[u]:
            # If the current route is faster than the saved route, update it!
            if dist[v] > dist[u] + w:
                dist[v] = dist[u] + w
                heapq.heappush(pq, (dist[v], v))

    return dist

# --- PART 2: GRAPHING TEMPLATE (Time Complexity) ---
sizes = []
times = []

for j in range(1000, 50000, 10000):
    g = Graph(j)
    
    # Randomly generate a city with 'j' roads
    for _ in range(j):
        u = random.randint(0, j-1)
        v = random.randint(0, j-1)
        w = random.randint(1, 10)
        if u != v:
            g.add_edge(u, v, w)

    start = time.time()
    dijkstra(g, 0) # Calculate shortest paths from intersection 0
    end = time.time()
    
    sizes.append(j)            
    times.append(end - start)  

# --- PART 3: TEXT VALIDATION ---
g = Graph(6)
edges = [
    (0,1,4), (0,2,1), (2,1,2), 
    (1,3,1), (2,3,5), (3,4,3), (4,5,2)
]

print(f"City Roads (Start, End, Time/Weight): {edges}")

for u, v, w in edges:
    g.add_edge(u, v, w)

# Find shortest times from intersection 0 to everywhere else
dist = dijkstra(g, 0)

print(f"Shortest travel times from intersection 0: {dist}")

# --- PART 4: SHOW THE GRAPH ---
plt.plot(sizes, times, marker='o')
plt.xlabel('Number of Intersections (N)')
plt.ylabel('Time Taken (Seconds)')
plt.title("Dijkstra's Shortest Path Time Complexity")
plt.show()