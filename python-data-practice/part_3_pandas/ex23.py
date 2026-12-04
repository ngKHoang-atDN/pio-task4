import os
import pandas as pd

csv_path = os.path.join(os.path.dirname(__file__), "students.csv")
df = pd.read_csv(csv_path)
df["average"] = df[["math", "physics", "programming"]].mean(axis=1).round(2)
df["result"] = ["Pass" if avg >= 5 else "Fail" for avg in df["average"]]

# Sắp xếp giảm dần theo average
df_sorted = df.sort_values(by="average", ascending=False)
print("Danh sách sắp xếp theo average giảm dần:")
print(df_sorted)

# Sinh viên có average cao nhất
top_student = df.loc[df["average"].idxmax()]
print(f"\nSinh viên điểm trung bình cao nhất: {top_student['Name']} ({top_student['average']})")

# Đếm số sinh viên Pass và Fail
print("\nSố lượng Pass / Fail:")
print(df["result"].value_counts())
