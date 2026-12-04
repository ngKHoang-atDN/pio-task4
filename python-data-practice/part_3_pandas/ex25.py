import pandas as pd
data = {
    "name": ["An", "Binh", "Cuong", "Dung"],
    "age": [20, None, 21, 22],
    "score": [8, 7, None, 9],
}
df = pd.DataFrame(data)

print("Dữ liệu ban đầu:")
print(df)

print("\nVị trí giá trị thiếu (isna):")
print(df.isna())

print("\nSố giá trị thiếu mỗi cột:")
print(df.isna().sum())

df_filled = df.copy()
df_filled["age"] = df_filled["age"].fillna(df_filled["age"].mean())
df_filled["score"] = df_filled["score"].fillna(df_filled["score"].mean())

print("\nSau khi thay bằng giá trị trung bình:")
print(df_filled)
