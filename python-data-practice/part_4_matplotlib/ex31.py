import os
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

study_hours = np.random.uniform(1, 10, 100)
scores_pos = 1.5 + 0.75 * study_hours + np.random.normal(0, 0.8, 100)
corr_pos = np.corrcoef(study_hours, scores_pos)[0, 1]

gaming_hours = np.random.uniform(1, 10, 100)
scores_neg = 9.5 - 0.65 * gaming_hours + np.random.normal(0, 0.8, 100)
corr_neg = np.corrcoef(gaming_hours, scores_neg)[0, 1]

print(f"Hệ số tương quan (Giờ học vs Điểm): {corr_pos:.3f}")
print(f"Hệ số tương quan (Giờ chơi game vs Điểm): {corr_neg:.3f}")
print("Nhận xét: Thời gian học có tương quan dương mạnh với điểm số (điểm dốc lên), trong khi dữ liệu tương quan âm có xu hướng dốc xuống.")

fig, axes = plt.subplots(1, 2, figsize=(11, 5))

axes[0].scatter(study_hours, scores_pos, color="tab:blue", alpha=0.8)
axes[0].set_title(f"Tương quan dương (r = {corr_pos:.2f})")
axes[0].set_xlabel("Số giờ học")
axes[0].set_ylabel("Điểm số")

axes[1].scatter(gaming_hours, scores_neg, color="tab:red", alpha=0.8)
axes[1].set_title(f"Tương quan âm (r = {corr_neg:.2f})")
axes[1].set_xlabel("Số giờ chơi game")
axes[1].set_ylabel("Điểm số")

plt.tight_layout()

output_dir = os.path.join(os.path.dirname(__file__), "outputs")
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "ex31_scatter_plot.png")
plt.savefig(output_path, dpi=150)
plt.show()
