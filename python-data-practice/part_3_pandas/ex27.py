import os
import pandas as pd

base_dir = os.path.dirname(__file__)
data_dir = os.path.join(base_dir, "data_csv")
os.makedirs(data_dir, exist_ok=True)

# Tạo 3 file CSV có cùng cấu trúc cột
df1 = pd.DataFrame({
    "Name": ["An", "Binh"],
    "age": [20, 21],
    "score": [8.5, 7.0],
})
df2 = pd.DataFrame({
    "Name": ["Binh", "Cuong"],  # Binh trùng với df1 để kiểm tra lọc trùng
    "age": [21, 20],
    "score": [7.0, 9.0],
})
df3 = pd.DataFrame({
    "Name": ["Dung", "Lan"],
    "age": [22, 20],
    "score": [6.5, 8.8],
})

file_paths = [
    os.path.join(data_dir, "group1.csv"),
    os.path.join(data_dir, "group2.csv"),
    os.path.join(data_dir, "group3.csv"),
]

df1.to_csv(file_paths[0], index=False)
df2.to_csv(file_paths[1], index=False)
df3.to_csv(file_paths[2], index=False)

dfs = [pd.read_csv(path) for path in file_paths]
merged_df = pd.concat(dfs, ignore_index=True)
print("Sau khi ghép (chưa lọc trùng):")
print(merged_df)

cleaned_df = merged_df.drop_duplicates()
print("\nSau khi loại bỏ dòng trùng lặp:")
print(cleaned_df)


output_path = os.path.join(base_dir, "merged_students.csv")
cleaned_df.to_csv(output_path, index=False)
