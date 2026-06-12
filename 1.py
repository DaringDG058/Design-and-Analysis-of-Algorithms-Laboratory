import random
import time
import matplotlib.pyplot as plt

# --- PART 1: THE CORE ALGORITHM ---
def merge(arr, l, m, r):
    n1, n2 = m - l + 1, r - m
    L, R = [0] * n1, [0] * n2

    for i in range(n1): L[i] = arr[l + i]
    for j in range(n2): R[j] = arr[m + 1 + j]

    i, j, k = 0, 0, l

    while i < n1 and j < n2:
        if L[i] <= R[j]:
            arr[k] = L[i]
            i += 1
        else:
            arr[k] = R[j]
            j += 1
        k += 1

    while i < n1:
        arr[k] = L[i]
        i += 1
        k += 1

    while j < n2:
        arr[k] = R[j]
        j += 1
        k += 1

def mergeSort(arr, l, r):
    if l < r:
        m = (l + r) // 2
        mergeSort(arr, l, m)
        mergeSort(arr, m + 1, r)
        merge(arr, l, m, r)

# --- PART 2: GRAPHING TEMPLATE (Time Complexity) ---
sizes = []
times = []
full_data = random.sample(range(150000), 100000)

for j in range(1000, 50000, 10000):
    test_data = full_data[:j] 
    
    start = time.time()
    mergeSort(test_data, 0, j - 1) 
    end = time.time()
    
    sizes.append(j)            
    times.append(end - start)  

# --- PART 3: TEXT VALIDATION (What you just asked for) ---
# Create a small list of 10 random numbers
small_data = [random.randint(1, 100) for _ in range(10)]

print(f"Original numbers: {small_data}")

# Sort the small list
mergeSort(small_data, 0, len(small_data) - 1)

print(f"Sorted numbers:   {small_data}")

# --- PART 4: SHOW THE GRAPH ---
plt.plot(sizes, times, marker='o')
plt.xlabel('Number of Elements (N)')
plt.ylabel('Time Taken (Seconds)')
plt.title('Merge Sort Time Complexity')
plt.show()