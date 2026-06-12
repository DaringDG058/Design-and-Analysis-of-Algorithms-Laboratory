import random
import time
import matplotlib.pyplot as plt

# --- PART 1: THE CORE ALGORITHM ---
def heapify(arr, n, i):
    largest = i
    l = 2 * i + 1
    r = 2 * i + 2

    if l < n and arr[i] < arr[l]:
        largest = l

    if r < n and arr[largest] < arr[r]:
        largest = r

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)

def heapSort(arr):
    n = len(arr)

    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    for i in range(n - 1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]
        heapify(arr, i, 0)

# --- PART 2: GRAPHING TEMPLATE (Time Complexity) ---
sizes = []
times = []
full_data = random.sample(range(150000), 100000)

for j in range(1000, 50000, 10000):
    test_data = full_data[:j] 
    
    start = time.time()
    heapSort(test_data) # TWEAK: Heap sort only needs the array as an argument
    end = time.time()
    
    sizes.append(j)            
    times.append(end - start)  

# --- PART 3: TEXT VALIDATION ---
small_data = [random.randint(1, 100) for _ in range(10)]
print(f"Original priorities: {small_data}")

heapSort(small_data)
print(f"Sorted priorities:   {small_data}")

# --- PART 4: SHOW THE GRAPH ---
plt.plot(sizes, times, marker='o')
plt.xlabel('Number of Elements (N)')
plt.ylabel('Time Taken (Seconds)')
plt.title('Heap Sort Time Complexity')
plt.show()