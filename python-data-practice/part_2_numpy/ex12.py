import numpy as np

A = np.arange(1, 26).reshape(5, 5)
print("Ma trận A:\n", A)

elem_2_3 = A[2, 3]
row_3 = A[3, :]
col_2 = A[:, 2]
top_left_3x3 = A[:3, :3]
even_elements = A[A % 2 == 0]

print("\nPhần tử tại A[2, 3]:", elem_2_3)
print("Toàn bộ hàng index 3:", row_3)
print("Toàn bộ cột index 2:", col_2)
print("Ma trận con 3x3 góc trên bên trái:\n", top_left_3x3)
print("Các phần tử chẵn:", even_elements)
