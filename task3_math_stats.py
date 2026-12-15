import numpy as np

# Dataset: marks of two subjects for 6 students
maths = np.array([78, 85, 62, 90, 55, 73])
science = np.array([82, 70, 68, 88, 60, 79])
print("Maths  :", maths)
print("Science:", science)

# Mathematical operations
print("\n--- Mathematical operations ---")
print("Addition      :", maths + science)
print("Subtraction   :", maths - science)
print("Multiplication:", maths * science)
print("Division      :", np.round(maths / science, 2))

# Statistical functions (on Maths marks)
print("\n--- Statistical functions (Maths) ---")
print("Mean              :", np.mean(maths))
print("Median            :", np.median(maths))
print("Minimum           :", np.min(maths))
print("Maximum           :", np.max(maths))
print("Standard deviation:", round(np.std(maths), 2))
print("Sum               :", np.sum(maths))
