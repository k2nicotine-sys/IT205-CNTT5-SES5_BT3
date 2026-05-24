branch_count = 3
class_count = 3
for branch in range(1, branch_count + 1):
    total_students = 0
    for classroom in range(1, class_count + 1):
        students = int(
            input(f'Nhập số học viên lớp {classroom} của Chi nhánh {branch}: ')
        )
        total_students += students
    print(f'Chi nhánh {branch}: {total_students} học viên')