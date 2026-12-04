import numpy as np

np.random.seed(42)
data = np.random.uniform(0, 100, 1000)

mean_val = np.mean(data)
var_val = np.var(data)
count_gt_50 = np.sum(data > 50)
top_10 = np.sort(data)[-10:]
matrix_100x100 = np.random.rand(100, 100)

print("Trung bình:", round(mean_val, 2))
print("Phương sai:", round(var_val, 2))
print("Số giá trị > 50:", count_gt_50)
print("10 giá trị lớn nhất:", np.round(top_10, 2))
print("Kích thước ma trận 100x100:", matrix_100x100.shape)
