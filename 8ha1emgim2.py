import numpy as np

def matrix_multiply_demo():
    # Create two random matrices
    # Matrix A: 3x4
    matrix_a = np.random.rand(3, 4)
    
    # Matrix B: 4x2
    matrix_b = np.random.rand(4, 2)
    
    # Perform matrix multiplication using np.dot()
    result_dot = np.dot(matrix_a, matrix_b)
    
    # Perform matrix multiplication using @ operator (Python 3.5+)
    result_at = matrix_a @ matrix_b
    
    # Perform matrix multiplication using np.matmul()
    result_matmul = np.matmul(matrix_a, matrix_b)
    
    print("Matrix A (3x4):")
    print(matrix_a)
    print("\nMatrix B (4x2):")
    print(matrix_b)
    print("\nResult using np.dot() (3x2):")
    print(result_dot)
    print("\nResult using @ operator (3x2):")
    print(result_at)
    print("\nResult using np.matmul() (3x2):")
    print(result_matmul)
    
    # Verify that all methods produce the same result
    print("\nAll methods produce the same result:", 
          np.allclose(result_dot, result_at) and np.allclose(result_at, result_matmul))

if __name__ == "__main__":
    matrix_multiply_demo()