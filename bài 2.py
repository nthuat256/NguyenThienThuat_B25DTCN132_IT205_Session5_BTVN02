# Chi nhánh 1: 30, 25, 28
# Chi nhánh 2: 20, 22, 18
# Chi nhánh 3: 35, 32, 30

#  chi nhánh 1 ban đầu biến tổng đang bằng 0 nên cộng tổng sẽ đúng là 83
# chi nhanh 2 lúc này biến đang 83 nên cộng thêm sẽ bị đẩy lên 143
# chi nhánh 3 nó cũng bị dính lỗi như thế 
branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

for branch in range(1, branch_count + 1):

    total_students = 0

    print(f"\nChi nhánh {branch}")

    for classroom in range(1, class_count + 1):
        student_count = int(input(f"Nhập số học viên lớp {classroom}: "))

        total_students += student_count

    print(f"Chi nhánh {branch}: {total_students} học viên")