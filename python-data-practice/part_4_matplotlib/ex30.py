import os
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)
scores = np.random.normal(7.0, 1.2, 1000)
mean_val = np.mean(scores)
median_val = np.median(scores)
plt.figure(figsize=(8, 5))
plt.hist(scores, bins=20, color="skyblue", edgecolor="black")
plt.axvline(mean_val, color="red", linestyle="--", linewidth=2, label=f"Mean = {mean_val:.2f}")
plt.axvline(median_val, color="green", linestyle="-.", linewidth=2, label=f"Median = {median_val:.2f}")

plt.title("Phân bố điểm số (1000 sinh viên)")
plt.xlabel("Điểm")
plt.ylabel("Số lượng")
plt.legend()
print(f"Mean = {mean_val:.2f}, Median = {median_val:.2f}")
print("Nhận xét: Dữ liệu có dạng hình chuông đối xứng quanh giá trị trung bình; Mean và Median gần như bằng nhau.")
output_dir = os.path.join(os.path.dirname(__file__), "outputs")
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "ex30_histogram.png")
plt.savefig(output_path, dpi=150)
plt.show()
