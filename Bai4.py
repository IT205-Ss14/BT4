def calculate_average(student):
    """
    Tính điểm trung bình của một sinh viên.
    """
    return (student["math"] + student["english"] + student["science"]) / 3

def input_student_records():
    """
    Nhập danh sách sinh viên và điểm từng môn.
    """
    records = []
    n = int(input("Nhập số lượng sinh viên: "))
    for i in range(n):
        name = input(f"Nhập tên sinh viên {i+1}: ")
        while True:
            try:
                math = float(input("Điểm Toán: "))
                english = float(input("Điểm Anh: "))
                science = float(input("Điểm Khoa học: "))
                if not (0 <= math <= 10 and 0 <= english <= 10 and 0 <= science <= 10):
                    print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10.")
                    continue
                break
            except ValueError:
                print("Lỗi: Vui lòng nhập số.")
        student = {
            "name": name,
            "math": math,
            "english": english,
            "science": science,
            "average": calculate_average({"math": math, "english": english, "science": science})
        }
        records.append(student)
    return records

def display_all_students(records):
    """
    Hiển thị danh sách sinh viên và điểm trung bình.
    """
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    print("========== DANH SÁCH SINH VIÊN ==========")
    for student in records:
        print(f"{student['name']} - TB: {student['average']:.2f}")
    print("=========================================")

def find_top_student(records):
    """
    Tìm sinh viên có điểm trung bình cao nhất.
    """
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    top_student = max(records, key=lambda s: s["average"])
    print("========== SINH VIÊN XUẤT SẮC ==========")
    print(f"{top_student['name']} - TB: {top_student['average']:.2f}")
    print("=========================================")

def find_lowest_student(records):
    """
    Tìm sinh viên có điểm trung bình thấp nhất.
    """
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    lowest_student = min(records, key=lambda s: s["average"])
    print("========== SINH VIÊN CẦN CẢI THIỆN ==========")
    print(f"{lowest_student['name']} - TB: {lowest_student['average']:.2f}")
    print("=============================================")

def main():
    records = []
    while True:
        print("""
========== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY ==========
1. Nhập danh sách sinh viên
2. Hiển thị danh sách sinh viên
3. Tìm sinh viên có điểm cao nhất
4. Tìm sinh viên có điểm thấp nhất
5. Thoát chương trình
===============================================================
""")
        try:
            choice = int(input("Nhập lựa chọn (1-5): "))
            if choice == 1:
                records = input_student_records()
            elif choice == 2:
                display_all_students(records)
            elif choice == 3:
                find_top_student(records)
            elif choice == 4:
                find_lowest_student(records)
            elif choice == 5:
                print("Cảm ơn bạn đã sử dụng hệ thống!")
                break
            else:
                print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 5.")
        except ValueError:
            print("Lỗi: Vui lòng nhập số nguyên.")

main()
