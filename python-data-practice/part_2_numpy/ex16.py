import numpy as np

A = np.arange(1, 13).reshape(3, 4)
b = np.array([10, 20, 30, 40])
c = np.array([100, 200, 300])

print("Ma trận A (3x4):\n", A)
print("Vector b (4 phần tử):", b)
print("Cộng b vào từng hàng (A + b):\n", A + b)

print("\nVector c (3 phần tử):", c)
print("Cộng c vào từng cột (A + c.reshape(3, 1)):\n", A + c.reshape(3, 1))
