students = [
    {"name": "An", "score": 8.5},
    {"name": "Binh", "score": 7.0},
    {"name": "Chi", "score": 9.2},
    {"name": "Dung", "score": 6.8},
    {"name": "Em", "score": 8.0},
]

print("Danh sách sinh viên:")
for s in students:
    print(s["name"], " : ", s["score"])
top_student = students[0]
for s in students:
    if s["score"] > top_student["score"]:
        top_student = s

print("\nSinh viên điểm cao nhất:", top_student["name"], ": ", top_student["score"])
total = 0
for s in students:
    total += s["score"]
avg = total / len(students)
print("Điểm trung bình cả lớp:", round(avg, 2))
print("\nSinh viên có điểm >= 8:")
for s in students:
    if s["score"] >= 8:
        print(s["name"], ":", s["score"])
