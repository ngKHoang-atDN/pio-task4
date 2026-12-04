import os
import pandas as pd

csv_path = os.path.join(os.path.dirname(__file__), "students.csv")
df = pd.read_csv(csv_path)

print("5 dòng đầu:")
print(df.head(5))

print("\n3 dòng cuối:")
print(df.tail(3))

print(f"\nKích thước (số hàng, số cột): {df.shape}")

print("\nThông tin tổng quan (info):")
df.info()

print("\nThống kê mô tả (describe):")
print(df.describe())
