import random
import time
import matplotlib.pyplot as plt

# --- PART 1: THE CORE ALGORITHM ---
def matrixChainOrder(p):
    n = len(p)
    m = [[0 for _ in range(n)] for _ in range(n)]
    
    for l in range(2, n):
        for i in range(1, n - l + 1):
            j = i + l - 1
            m[i][j] = float('inf')
            
            for k in range(i, j):
                cost = m[i][k] + m[k+1][j] + p[i-1] * p[k] * p[j]
                
                if cost < m[i][j]:
                    m[i][j] = cost
                    
    return m[1][n-1]

# --- PART 2: GRAPHING TEMPLATE (Time Complexity) ---
sizes = []
times = []

# TWEAK: DP is O(n^3). We MUST use much smaller numbers (10 to 200) or it will freeze!
for j in range(10, 200, 20):
    # p is an array of matrix dimensions
    p = [random.randint(5, 50) for _ in range(j)] 
    
    start = time.time()
    matrixChainOrder(p) 
    end = time.time()
    
    sizes.append(j)            
    times.append(end - start)  

# --- PART 3: TEXT VALIDATION ---
# TWEAK: Using the exact dimensions your teacher provided in the original code
p = [10, 30, 5, 60]
print(f"Matrix dimensions: {p}")

min_cost = matrixChainOrder(p)
print(f"Minimum scalar multiplications: {min_cost}")

# --- PART 4: SHOW THE GRAPH ---
plt.plot(sizes, times, marker='o')
plt.xlabel('Number of Matrices (N)')
plt.ylabel('Time Taken (Seconds)')
plt.title('Matrix Chain Multiplication (DP) Time Complexity')
plt.show()