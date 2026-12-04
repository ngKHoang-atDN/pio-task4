import pandas as pd

df_students = pd.DataFrame({
    "student_id": ["S01", "S02", "S03", "S04"],
    "name": ["An", "Binh", "Cuong", "Dung"],
})

df_majors = pd.DataFrame({
    "student_id": ["S02", "S03", "S04", "S05"],
    "major": ["Data Science", "AI", "Software Engineering", "Cyber Security"],
})

print("Inner merge (chỉ giữ student_id có ở cả 2 bảng):")
print(pd.merge(df_students, df_majors, on="student_id", how="inner"))

print("\nLeft merge (giữ toàn bộ bảng trái, thiếu bên phải điền NaN):")
print(pd.merge(df_students, df_majors, on="student_id", how="left"))

print("\nOuter merge (giữ toàn bộ cả 2 bảng, thiếu điền NaN):")
print(pd.merge(df_students, df_majors, on="student_id", how="outer"))

