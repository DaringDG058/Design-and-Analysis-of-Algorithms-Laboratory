import random
import time
import matplotlib.pyplot as plt
import heapq
import string

# --- PART 1: THE CORE ALGORITHM ---
class Node:
    def __init__(self, char, freq):
        self.char = char      # The actual letter (like 'a')
        self.freq = freq      # How many times it appears
        self.left = None
        self.right = None

    # Tells Python how to compare two nodes (lowest frequency goes first)
    def __lt__(self, other):
        return self.freq < other.freq

def buildTree(text):
    # 1. Tally up how many times each character appears
    freq = {}
    for ch in text:
        freq[ch] = freq.get(ch, 0) + 1

    # 2. Put all characters into a Priority Queue (our to-do list)
    pq = []
    for ch, count in freq.items():
        heapq.heappush(pq, Node(ch, count))

    # 3. Combine the two rarest items until only 1 giant tree remains
    while len(pq) > 1:
        left = heapq.heappop(pq)
        right = heapq.heappop(pq)

        # Create a new blank parent node holding the combined frequencies
        merged = Node(None, left.freq + right.freq)
        merged.left = left
        merged.right = right

        heapq.heappush(pq, merged)

    return pq[0] # Return the very top root of the tree

def getCodes(root, current_code, codes_dict):
    if root is None:
        return
    
    # If we hit a leaf node (it has an actual character), save its code!
    if root.char is not None:
        codes_dict[root.char] = current_code
        
    # Explore left (add "0" to the code) and explore right (add "1")
    getCodes(root.left, current_code + "0", codes_dict)
    getCodes(root.right, current_code + "1", codes_dict)

def huffmanCoding(text):
    root = buildTree(text)
    codes = {}
    getCodes(root, "", codes)
    
    # Translate the entire original text into 0s and 1s
    encoded = "".join(codes[ch] for ch in text)
    return codes, encoded

# --- PART 2: GRAPHING TEMPLATE (Time Complexity) ---
sizes = []
times = []

for j in range(1000, 50000, 10000):
    # Generate random gibberish text of length 'j'
    test_text = ''.join(random.choices(string.ascii_lowercase + " ", k=j))
    
    start = time.time()
    huffmanCoding(test_text)
    end = time.time()
    
    sizes.append(j)            
    times.append(end - start)  

# --- PART 3: TEXT VALIDATION ---
text = "telecom compression"
print(f"Original Text: {text}")

codes, encoded = huffmanCoding(text)
print(f"Huffman Codes: {codes}")
print(f"Encoded Text:  {encoded}")

# --- PART 4: SHOW THE GRAPH ---
plt.plot(sizes, times, marker='o')
plt.xlabel('Number of Characters (N)')
plt.ylabel('Time Taken (Seconds)')
plt.title('Huffman Coding Time Complexity')
plt.show()