import numpy as np

np.random.seed(7)

for dim in [3, 5, 10]:
    v1 = np.random.randint(1, 10, size=dim)
    v2 = np.random.randint(1, 10, size=dim)

    dot1 = np.dot(v1, v2)
    dot2 = v1 @ v2

    print(f"Vector {dim} phần tử:")
    print("  np.dot(v1, v2) =", dot1)
    print("  v1 @ v2        =", dot2)
    print("  Giống nhau?    =", dot1 == dot2)
