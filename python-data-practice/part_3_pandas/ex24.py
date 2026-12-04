import os
import pandas as pd
csv_path = os.path.join(os.path.dirname(__file__), "students.csv")
df = pd.read_csv(csv_path)

df["class"] = ["A", "A", "B", "B", "A", "B", "A"]
print("1. Điểm trung bình từng môn theo lớp:")
mean_by_class = df.groupby("class")[["math", "physics", "programming"]].mean().round(2)
print(mean_by_class)
print("\n2. Điểm programming cao nhất mỗi lớp:")
print(df.groupby("class")["programming"].max())
print("\n3. Số sinh viên trong mỗi lớp:")
print(df.groupby("class")["Name"].count())

# So sánh kết quả học tập giữa lớp A và lớp B
avg_a = mean_by_class.loc["A"].mean()
avg_b = mean_by_class.loc["B"].mean()
print(f"\nSo sánh: Trung bình 3 môn lớp A = {avg_a:.2f}, lớp B = {avg_b:.2f}.")
if avg_a > avg_b:
    print("Lớp A có điểm trung bình chung cao hơn lớp B.")
elif avg_b > avg_a:
    print("Lớp B có điểm trung bình chung cao hơn lớp A.")
else:
    print("Hai lớp có điểm trung bình chung bằng nhau.")
