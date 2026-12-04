import os
import matplotlib.pyplot as plt

subjects = ["Math", "Physics", "Programming", "English"]
scores = [8, 7, 9, 6]

plt.figure(figsize=(8, 5))
bars = plt.bar(subjects, scores, color=["tab:blue", "tab:green", "tab:orange", "tab:purple"])

# Hiển thị giá trị trên đầu mỗi cột
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, height + 0.2, str(height), ha="center")

plt.ylim(0, 10)
plt.title("Điểm số các môn học")
plt.xlabel("Môn học")
plt.ylabel("Điểm")

best_idx = scores.index(max(scores))
print(f"Môn có điểm cao nhất: {subjects[best_idx]} ({scores[best_idx]})")

output_dir = os.path.join(os.path.dirname(__file__), "outputs")
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "ex29_bar_chart.png")
plt.savefig(output_path, dpi=150)
plt.show()
