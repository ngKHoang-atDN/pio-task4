import os
import pandas as pd

csv_path = os.path.join(os.path.dirname(__file__), "students.csv")
df = pd.read_csv(csv_path)

print("1. Cột Name:")
print(df["Name"])

print("\n2. Hai cột math và physics:")
print(df[["math", "physics"]])

print("\n3. 3 sinh viên đầu tiên (dùng iloc):")
print(df.iloc[:3])

print("\n4. Sinh viên có điểm math >= 8 (dùng loc):")
print(df.loc[df["math"] >= 8])

print("\n5. Sinh viên có age >= 21 và programming >= 8:")
print(df[(df["age"] >= 21) & (df["programming"] >= 8)])
