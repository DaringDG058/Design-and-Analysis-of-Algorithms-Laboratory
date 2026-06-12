import random
import time
import matplotlib.pyplot as plt
import string # TWEAK: We need this to generate random letters!

# --- PART 1: THE CORE ALGORITHM ---
def lcs(X, Y):
    m = len(X)
    n = len(Y)
    L = [[0 for _ in range(n+1)] for _ in range(m+1)]
    
    # Build the DP table
    for i in range(1, m+1):
        for j in range(1, n+1):
            if X[i-1] == Y[j-1]:
                L[i][j] = L[i-1][j-1] + 1
            else:
                L[i][j] = max(L[i-1][j], L[i][j-1])
                
    # Reconstruct the matching sequence
    i, j = m, n
    lcs_seq = []
    
    while i > 0 and j > 0:
        if X[i-1] == Y[j-1]:
            lcs_seq.append(X[i-1])
            i -= 1
            j -= 1
        elif L[i-1][j] > L[i][j-1]:
            i -= 1
        else:
            j -= 1
            
    lcs_seq.reverse()
    return "".join(lcs_seq)

# --- PART 2: GRAPHING TEMPLATE (Time Complexity) ---
sizes = []
times = []

# TWEAK: DP is O(m*n). Keep data sizes small (10 to 200).
for j in range(10, 200, 20):
    # TWEAK: Generate random strings of letters instead of numbers
    X_test = ''.join(random.choices(string.ascii_lowercase, k=j))
    Y_test = ''.join(random.choices(string.ascii_lowercase, k=j))
    
    start = time.time()
    lcs(X_test, Y_test) 
    end = time.time()
    
    sizes.append(j)            
    times.append(end - start)  

# --- PART 3: TEXT VALIDATION ---
# TWEAK: Using the exact string text your teacher provided
X_val = "AGGTAB"
Y_val = "GXTXAYB"
print(f"Essay 1: {X_val}")
print(f"Essay 2: {Y_val}")

result = lcs(X_val, Y_val)
print(f"Longest Common Subsequence: {result}")

# --- PART 4: SHOW THE GRAPH ---
plt.plot(sizes, times, marker='o')
plt.xlabel('String Length (N)')
plt.ylabel('Time Taken (Seconds)')
plt.title('Longest Common Subsequence Time Complexity')
plt.show()