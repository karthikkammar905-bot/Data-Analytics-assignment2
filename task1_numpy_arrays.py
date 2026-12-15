import numpy as np

# Array with 10 numbers
arr = np.array([12, 45, 7, 23, 56, 89, 34, 67, 21, 90])
print("Array:", arr)
print("Shape:", arr.shape)
print("Size :", arr.size)
print("Data type:", arr.dtype)

# One-dimensional array
one_d = np.array([1, 2, 3, 4, 5])
print("\n1-D array:", one_d)
print("Dimensions:", one_d.ndim)

# Two-dimensional array
two_d = np.array([[1, 2, 3],
                  [4, 5, 6]])
print("\n2-D array:\n", two_d)
print("Dimensions:", two_d.ndim)
print("Shape:", two_d.shape)
