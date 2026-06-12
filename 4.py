import random
import time
import matplotlib.pyplot as plt

# --- PART 1: THE CORE ALGORITHM ---
def countingSort(arr, max_value=100):
    n = len(arr)
    # Create an array to hold the tally of each possible mark
    count = [0] * (max_value + 1)
    
    # Store the frequency (tally) of each mark
    for i in range(n):
        count[arr[i]] += 1
        
    # Reconstruct the sorted array using the tallies
    index = 0
    for mark in range(max_value + 1):
        while count[mark] > 0:
            arr[index] = mark
            index += 1
            count[mark] -= 1

# --- PART 2: GRAPHING TEMPLATE (Time Complexity) ---
sizes = []
times = []
# TWEAK: The random data must be within our specific range of 0 to 100
full_data = [random.randint(0, 100) for _ in range(100000)]

for j in range(1000, 50000, 10000):
    test_data = full_data[:j] 
    
    start = time.time()
    countingSort(test_data) 
    end = time.time()
    
    sizes.append(j)            
    times.append(end - start)  

# --- PART 3: TEXT VALIDATION ---
# TWEAK: Small data must also be bounded between 0 and 100
small_data = [random.randint(0, 100) for _ in range(10)]
print(f"Original marks: {small_data}")

countingSort(small_data)
print(f"Sorted marks:   {small_data}")

# --- PART 4: SHOW THE GRAPH ---
plt.plot(sizes, times, marker='o')
plt.xlabel('Number of Elements (N)')
plt.ylabel('Time Taken (Seconds)')
plt.title('Counting Sort Time Complexity')
plt.show()