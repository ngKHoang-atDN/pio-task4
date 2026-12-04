import numpy as np

np.random.seed(123)
x1 = np.random.normal(50, 10, 100)
x2 = 2 * x1 + np.random.normal(0, 3, 100)    
x3 = -1.5 * x1 + np.random.normal(0, 5, 100)  
x4 = np.random.normal(0, 1, 100)             

data = np.column_stack([x1, x2, x3, x4])
corr = np.corrcoef(data, rowvar=False)

print("Ma trận tương quan:\n", np.round(corr, 3))
n = corr.shape[0]
best_i, best_j = 0, 1
max_abs = 0

for i in range(n):
    for j in range(i + 1, n):
        if abs(corr[i, j]) > max_abs:
            max_abs = abs(corr[i, j])
            best_i, best_j = i, j
            
print(f"\nCặp biến tương quan mạnh nhất: Biến {best_i} và Biến {best_j} (r = {corr[best_i, best_j]:.3f})")
