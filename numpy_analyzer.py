import numpy as np

# Read the number of elements
n = int(input().strip())

# Read n space-separated integers and create a NumPy array
arr = np.array(list(map(int, input().split()))[:n])

# 1. Display maximum, minimum, and mean
print(f"Maximum: {np.max(arr)}")
print(f"Minimum: {np.min(arr)}")
print(f"Mean: {np.mean(arr):.2f}")

# 2. Display elements at indices 1, 3, 5, ... using slicing
print(f"Odd-indexed elements: {arr[1::2]}")

# 3. Add 5 to every element using a vectorized operation
added_arr = arr + 5
print(f"Array after adding 5: {added_arr}")
