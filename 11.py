import random
import time
import matplotlib.pyplot as plt

# --- PART 1: THE CORE ALGORITHM ---
class Graph:
    def __init__(self, n): # FIXED TYPO: Needs double underscores!
        self.V = n
        self.adj = [[] for _ in range(n)]

    def add_edge(self, u, v):
        self.adj[u].append(v)

def DFSVisit(graph, u, visited, disc, finish, timer):
    # 1. Mark folder as visited and log discovery time
    visited[u] = True
    timer[0] += 1
    disc[u] = timer[0]

    # 2. Dive into sub-folders
    for v in graph.adj[u]:
        if not visited[v]:
            DFSVisit(graph, v, visited, disc, finish, timer)

    # 3. Finished exploring, log exit time
    timer[0] += 1
    finish[u] = timer[0]

def DFS(graph):
    visited = [False] * graph.V
    disc = [0] * graph.V
    finish = [0] * graph.V
    timer = [0] # Global clock using a list

    for u in range(graph.V):
        if not visited[u]:
            DFSVisit(graph, u, visited, disc, finish, timer)

    return disc, finish

# --- PART 2: GRAPHING TEMPLATE (Time Complexity) ---
sizes = []
times = []

# TWEAK: Keep sizes small (10 to 500) to avoid Python's recursion crash
for j in range(10, 500, 50):
    g_test = Graph(j)
    
    for _ in range(j):
        u = random.randint(0, j-1)
        v = random.randint(0, j-1)
        g_test.add_edge(u, v)

    start = time.time()
    DFS(g_test)
    end = time.time()
    
    sizes.append(j)            
    times.append(end - start)  

# --- PART 3: TEXT VALIDATION ---
g = Graph(7)
edges = [(0,1), (0,2), (1,3), (1,4), (2,5), (5,6)]

print(f"Directory Links: {edges}")

for u, v in edges:
    g.add_edge(u, v)

disc, finish = DFS(g)

print("Node   Discovery   Finish")
for i in range(g.V):
    # Formatted slightly to keep the columns aligned nicely
    print(f"{i}        {disc[i]:02d}          {finish[i]:02d}")

# --- PART 4: SHOW THE GRAPH ---
plt.plot(sizes, times, marker='o')
plt.xlabel('Number of Files/Folders (V)')
plt.ylabel('Time Taken (Seconds)')
plt.title('DFS Traversal Time Complexity')
plt.show() 