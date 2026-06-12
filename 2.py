import random
import time
import matplotlib.pyplot as plt

# --- PART 1: THE CORE ALGORITHM ---
def partition(arr, l, r):
    rand_idx = random.randint(l, r)
    arr[rand_idx], arr[r] = arr[r], arr[rand_idx]
    
    pivot = arr[r]
    i = l - 1
    
    for j in range(l, r):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
            
    arr[i + 1], arr[r] = arr[r], arr[i + 1]
    return i + 1

def ranQuickSort(arr, l, r):
    if l < r:
        pi = partition(arr, l, r)
        ranQuickSort(arr, l, pi - 1)
        ranQuickSort(arr, pi + 1, r)

# --- PART 2: GRAPHING TEMPLATE (Time Complexity) ---
sizes = []
times = []
full_data = random.sample(range(150000), 100000)

for j in range(1000, 50000, 10000):
    test_data = full_data[:j] 
    
    start = time.time()
    ranQuickSort(test_data, 0, j - 1) 
    end = time.time()
    
    sizes.append(j)            
    times.append(end - start)  

# --- PART 3: TEXT VALIDATION ---
small_data = [random.randint(1, 100) for _ in range(10)]
print(f"Original packages: {small_data}")

ranQuickSort(small_data, 0, len(small_data) - 1)
print(f"Sorted packages:   {small_data}")

# --- PART 4: SHOW THE GRAPH ---
plt.plot(sizes, times, marker='o')
plt.xlabel('Number of Elements (N)')
plt.ylabel('Time Taken (Seconds)')
plt.title('Randomized Quick Sort Time Complexity')
plt.show()