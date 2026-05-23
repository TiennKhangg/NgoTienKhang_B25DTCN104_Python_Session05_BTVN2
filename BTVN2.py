branch_count = int(input("Nhập số lượng chi nhánh:  "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))
for i in range(1, branch_count + 1):
    print(f"Chi nhánh {i}")
    total_students = 0
    for j in range(1, class_count + 1):
        student_count = int(input(f"Nhập số học viên lớp {i}:   "))
        total_students += student_count
    print(f"Chi nhánh {i}:  {total_students} học viên")