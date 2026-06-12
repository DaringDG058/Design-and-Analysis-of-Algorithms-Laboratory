import random
import time
import matplotlib.pyplot as plt

# --- PART 1: THE CORE ALGORITHM ---
def select(arr, k):
    # Base case: If it's 5 items or fewer, just sort it and grab the item
    if len(arr) <= 5:
        return sorted(arr)[k]

    # 1. Chop into groups of 5, sort each group, and grab its median
    medians = [sorted(arr[i:i+5])[len(arr[i:i+5])//2] for i in range(0, len(arr), 5)]

    # 2. Find the perfect pivot (the median of our medians)
    pivot = select(medians, len(medians) // 2)

    # 3. Toss the numbers into buckets using list comprehensions
    low = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    high = [x for x in arr if x > pivot]

    # 4. Recursively search the correct bucket
    if k < len(low):
        return select(low, k)
    elif k < len(low) + len(equal):
        return pivot
    else:
        return select(high, k - len(low) - len(equal))

def medianSelect(arr):
    return select(arr, len(arr) // 2)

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