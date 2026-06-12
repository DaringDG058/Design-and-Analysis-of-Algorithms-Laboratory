import random
import time
import matplotlib.pyplot as plt

# --- PART 1: THE CORE ALGORITHM (Disjoint-Set Class) ---
class DisjointSet:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x]) 
        return self.parent[x]

    def union(self, x, y):
        rootX = self.find(x)
        rootY = self.find(y)

        if rootX == rootY:
            return

        if self.rank[rootX] < self.rank[rootY]:
            self.parent[rootX] = rootY
        elif self.rank[rootX] > self.rank[rootY]:
            self.parent[rootY] = rootX
        else:
            self.parent[rootY] = rootX
            self.rank[rootX] += 1

# --- PART 2: GRAPHING TEMPLATE (Time Complexity) ---
sizes = []
times = []
full_data = random.sample(range(150000), 100000)

for j in range(1000, 50000, 10000):
    ds = DisjointSet(j)
    
    start = time.time()
    # Create a long chain of friendships
    for i in range(j - 1):
        ds.union(i, i + 1)
    # Search for everyone's ultimate friend group
    for i in range(j):
        ds.find(i)
    end = time.time()
    
    sizes.append(j)            
    times.append(end - start)  

# --- PART 3: TEXT VALIDATION ---
n = 10
ds = DisjointSet(n)
connections = [(0,1), (1,2), (3,4), (2,4), (6,7), (7,8)]

print(f"Friend connections made: {connections}")

for u, v in connections:
    ds.union(u, v)

# Group everyone by their "ultimate boss" friend
groups = {}
for i in range(n):
    root = ds.find(i)
    if root not in groups:
        groups[root] = []
    groups[root].append(i)

print(f"Final friend groups: {list(groups.values())}")

# --- PART 4: SHOW THE GRAPH ---
plt.plot(sizes, times, marker='o')
plt.xlabel('Number of Users (N)')
plt.ylabel('Time Taken (Seconds)')
plt.title('Disjoint-Set (Union-Find) Time Complexity')
plt.show()