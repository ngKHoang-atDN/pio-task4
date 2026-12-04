import os
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# Tạo Figure gồm 2x2 = 4 vùng biểu đồ
fig, axes = plt.subplots(2, 2, figsize=(10, 8))

# 1. Line chart
x_line = [1, 2, 3, 4, 5, 6]
y_line = [10, 14, 12, 18, 22, 25]
axes[0, 0].plot(x_line, y_line, marker="o", color="tab:blue")
axes[0, 0].set_title("Line Chart")
axes[0, 0].set_xlabel("Tháng")
axes[0, 0].set_ylabel("Doanh thu")

# 2. Bar chart
categories = ["Toán", "Lý", "Hóa", "Anh"]
scores = [8.5, 7.2, 7.8, 9.0]
axes[0, 1].bar(categories, scores, color="tab:green")
axes[0, 1].set_title("Bar Chart")
axes[0, 1].set_xlabel("Môn học")
axes[0, 1].set_ylabel("Điểm trung bình")

# 3. Histogram
hist_data = np.random.normal(7.0, 1.2, 200)
axes[1, 0].hist(hist_data, bins=15, color="tab:orange", edgecolor="black")
axes[1, 0].set_title("Histogram")
axes[1, 0].set_xlabel("Giá trị")
axes[1, 0].set_ylabel("Tần suất")

# 4. Scatter plot
x_scatter = np.random.uniform(1, 10, 50)
y_scatter = 2 * x_scatter + np.random.normal(0, 2, 50)
axes[1, 1].scatter(x_scatter, y_scatter, color="tab:red")
axes[1, 1].set_title("Scatter Plot")
axes[1, 1].set_xlabel("X")
axes[1, 1].set_ylabel("Y")

# Tiêu đề chung cho toàn Figure và điều chỉnh khoảng cách tránh chồng lấn
fig.suptitle("Tổng hợp 4 loại biểu đồ với Subplots", fontsize=14, fontweight="bold")
plt.tight_layout()

output_dir = os.path.join(os.path.dirname(__file__), "outputs")
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "ex33_subplots.png")
plt.savefig(output_path, dpi=150)
plt.show()
