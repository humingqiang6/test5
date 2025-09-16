import numpy as np

# Create two sample matrices
A = np.array([[1, 2, 3],
              [4, 5, 6]])

B = np.array([[7, 8],
              [9, 10],
              [11, 12]])

# Perform matrix multiplication using @ operator (Python 3.5+)
C = A @ B

print("Matrix A (2x3):")
print(A)
print("\nMatrix B (3x2):")
print(B)
print("\nMatrix multiplication result A @ B (2x2):")
print(C)

# Alternative ways to perform matrix multiplication
# C = np.dot(A, B)
# C = np.matmul(A, B)