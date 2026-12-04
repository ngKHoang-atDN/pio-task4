import numpy as np

scores = np.array([7, 8, 9, 6, 5, 8, 9, 10, 7, 6])

mean_val = np.mean(scores)
median_val = np.median(scores)
std_val = np.std(scores)
max_val = np.max(scores)
min_val = np.min(scores)
count_ge_8 = np.sum(scores >= 8)
scaled = (scores - min_val) / (max_val - min_val)

print("Dữ liệu:", scores)
print(f"Mean: {mean_val:.2f}")
print(f"Median: {median_val:.2f}")
print(f"Standard deviation: {std_val:.4f}")
print(f"Max: {max_val}, Min: {min_val}")
print(f"Số điểm >= 8: {count_ge_8}")
print("Min-Max Scaled:", np.round(scaled, 4))
