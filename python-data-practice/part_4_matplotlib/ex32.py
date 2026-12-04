import os
import matplotlib.pyplot as plt

activities = ["Study", "Gaming", "Coding", "Entertainment"]
hours = [5, 2, 6, 3]

plt.figure(figsize=(7, 7))
plt.pie(hours, labels=activities, autopct="%.1f%%", startangle=90)
plt.axis("equal")
plt.title("Tỷ lệ thời gian sử dụng máy tính")
max_idx = hours.index(max(hours))
print(f"Hoạt động chiếm nhiều thời gian nhất: {activities[max_idx]} ({hours[max_idx]} giờ)")
output_dir = os.path.join(os.path.dirname(__file__), "outputs")
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "ex32_pie_chart.png")
plt.savefig(output_path, dpi=150)
plt.show()
