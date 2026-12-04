def find_student_by_id(students, student_id):
    for s in students:
        if s["id"] == student_id:
            return s
    return None


def add_student(students):
    student_id = input("Nhập mã sinh viên: ")
    if find_student_by_id(students, student_id) is not None:
        print("Mã sinh viên đã tồn tại!")
        return

    name = input("Nhập họ tên: ")
    gpa = float(input("Nhập điểm trung bình: "))
    students.append({"id": student_id, "name": name, "gpa": gpa})
    print("Đã thêm sinh viên.")


def delete_student(students):
    student_id = input("Nhập mã sinh viên cần xóa: ")
    student = find_student_by_id(students, student_id)
    if student is None:
        print("Không tìm thấy sinh viên.")
        return

    students.remove(student)
    print("Đã xóa sinh viên.")


def search_student(students):
    keyword = input("Nhập tên cần tìm: ").lower()
    found = False
    for s in students:
        if keyword in s["name"].lower():
            print(s["id"], "-", s["name"], "-", s["gpa"])
            found = True
    if not found:
        print("Không tìm thấy sinh viên phù hợp.")


def display_students(students):
    if len(students) == 0:
        print("Danh sách trống.")
        return

    print("\nDanh sách sinh viên:")
    for s in students:
        print(s["id"], "-", s["name"], "-", s["gpa"])


def main():
    students = []
    while True:
        print("\n--- QUẢN LÝ SINH VIÊN ---")
        print("1. Thêm sinh viên")
        print("2. Xóa sinh viên")
        print("3. Tìm kiếm theo tên")
        print("4. Hiển thị danh sách")
        print("0. Thoát")

        choice = input("Chọn chức năng: ")
        if choice == "1":
            add_student(students)
        elif choice == "2":
            delete_student(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            display_students(students)
        elif choice == "0":
            print("Thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()
