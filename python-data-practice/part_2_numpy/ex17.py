import numpy as np
def euclidean_distance(v1, v2):
    return np.sqrt(np.sum((v1 - v2) ** 2))

pairs = [
    (np.array([0.0, 0.0]), np.array([3.0, 4.0])),
    (np.array([1.0, 2.0, 3.0]), np.array([4.0, 6.0, 3.0])),
    (np.array([2.5, -1.0, 0.0, 5.0]), np.array([-1.5, 2.0, 3.0, 1.0])),
]

for i, (u, v) in enumerate(pairs, start=1):
    dist = euclidean_distance(u, v)
    print(f"Cặp {i}: khoảng cách = {dist:.4f}")
