import os
import matplotlib.pyplot as plt

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
temperature = [28, 30, 29, 31, 32, 30, 27]

plt.figure(figsize=(8, 5))
plt.plot(days, temperature, marker="o", color="tab:blue", label="Nhiệt độ (°C)")
plt.title("Nhiệt độ trong 7 ngày")
plt.xlabel("Ngày")
plt.ylabel("Nhiệt độ (°C)")
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()

output_dir = os.path.join(os.path.dirname(__file__), "outputs")
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "ex28_line_chart.png")
plt.savefig(output_path, dpi=150)
plt.show()
