import numpy as np

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print("A + B =\n", A + B)
print("A - B =\n", A - B)
print("Nhân từng phần tử (A * B) =\n", A * B)
print("Nhân ma trận (A @ B) =\n", A @ B)
print("Chuyển vị của A (A.T) =\n", A.T)
print("Định thức của A:", round(float(np.linalg.det(A)), 4))
