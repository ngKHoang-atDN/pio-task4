student = {"name": "Dai","age": 20,"scores": [8.0, 7.5, 9.0],
}

def get_average_score(student_info):
    scores = student_info.get("scores", [])
    return sum(scores) / len(scores) if scores else 0.0

print("Tên sinh viên:", student["name"])
print(f"Điểm trung bình: {get_average_score(student):.2f}")
student["major"] = "Comuter Eng "
student["age"] = 21
print("Thông tin sau khi cập nhật:", student)
