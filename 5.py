import random
import time
import matplotlib.pyplot as plt

# --- PART 1: THE CORE ALGORITHM ---
def partition(arr, pivot):
    low = []
    high = []
    equal = []

    for x in arr:
        if x < pivot:
            low.append(x)
        elif x > pivot:
            high.append(x)
        else:
            equal.append(x)

    return low, equal, high

def select(arr, k):
    if len(arr) <= 5:
        arr.sort()
        return arr[k]

    # Divide the array into tiny groups of 5 elements each
    groups = [arr[i:i+5] for i in range(0, len(arr), 5)]

    # Find the median of each tiny group
    medians = []
    for g in groups:
        g.sort()
        medians.append(g[len(g)//2])

    # Recursively find the true median of those collected medians
    pivot = select(medians, len(medians)//2)

    # Use that perfect pivot to split our array
    low, equal, high = partition(arr, pivot)

    # Figure out which pile holds our target index 'k'
    if k < len(low):
        return select(low, k)
    elif k < len(low) + len(equal):
        return pivot
    else:
        return select(high, k - len(low) - len(equal))

def medianSelect(arr):
    n = len(arr)
    return select(arr, n // 2)

# --- PART 2: GRAPHING TEMPLATE (Time Complexity) ---
sizes = []
times = []
full_data = random.sample(range(150000), 100000)

for j in range(1000, 50000, 10000):
    test_data = full_data[:j] 
    
    start = time.time()
    medianSelect(test_data) 
    end = time.time()
    
    sizes.append(j)            
    times.append(end - start)  

# --- PART 3: TEXT VALIDATION ---
# TWEAK: Generating 11 random numbers to find an exact median
small_data = [random.randint(1, 100) for _ in range(11)]
print(f"Patient waiting times: {small_data}")

median = medianSelect(small_data)
print(f"Median waiting time: {median}")

# --- PART 4: SHOW THE GRAPH ---
plt.plot(sizes, times, marker='o')
plt.xlabel('Number of Patients (N)')
plt.ylabel('Time Taken (Seconds)')
plt.title('Median Selection Time Complexity')
plt.show()