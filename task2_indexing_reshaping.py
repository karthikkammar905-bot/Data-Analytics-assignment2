import numpy as np

arr = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120])
print("Original array:", arr)

# Indexing
print("\nFirst element :", arr[0])
print("Fifth element :", arr[4])
print("Last element  :", arr[-1])

# Slicing
print("\nElements 2 to 5 (arr[2:6]):", arr[2:6])
print("Every second element (arr[::2]):", arr[::2])

# Two-dimensional array
matrix = np.array([[1, 2, 3, 4],
                   [5, 6, 7, 8],
                   [9, 10, 11, 12]])
print("\n2-D array:\n", matrix)
print("Second row   :", matrix[1])
print("Third column :", matrix[:, 2])
print("Element at row 1, column 3:", matrix[0, 2])

# Reshaping
reshaped_3x4 = arr.reshape(3, 4)
reshaped_2x6 = arr.reshape(2, 6)
reshaped_4x3 = arr.reshape(4, 3)
print("\nReshaped to 3x4:\n", reshaped_3x4)
print("\nReshaped to 2x6:\n", reshaped_2x6)
print("\nReshaped to 4x3:\n", reshaped_4x3)
print("\nFlattened back:", reshaped_4x3.flatten())
