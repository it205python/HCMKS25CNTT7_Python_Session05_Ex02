# branch_count = int(input('Nhập số lượng chi nhánh: '))
# class_count = int(input('Nhập số lớp học của mỗi chi nhánh: '))

# total_students = 0

# for branch in range(1, branch_count + 1):
#     print(f'\nChi nhánh {branch}')

#     for classroom in range(1, class_count + 1):
#         student_count = int(input(f'Nhập số học viên lớp {classroom}: '))
#         total_students += student_count

#     print(f'Chi nhánh {branch}: {total_students} học viên')

# (1) Phân tích lỗi
# Dò luồng thực thi trace code với các test case sau:
# Chi nhánh 1
# Chi nhánh 2
# Chi nhánh 3
# Cần giải thích rõ:
# - Vì sao Chi nhánh 1 hiển thị đúng là 83 học viên.
# - Vì sao Chi nhánh 2 đúng là 60 nhưng hệ thống lại hiển thị 143 học viên.
# - Vì sao Chi nhánh 3 đúng là 97 nhưng hệ thống lại hiển thị 240 học viên.
# bởi đang đặt biến đếm total_students bên ngoài vòng for
# nên nó sẽ cộng dồn của từ chi nhánh 1 mà không reset lại biến đếm


# (2) Sửa lỗi
# Viết lại source code đúng chuẩn.
# Đảm bảo hệ thống thống kê chính xác:
# - Mỗi chi nhánh phải có tổng học viên riêng.
# - Khi chuyển sang chi nhánh mới, biến tổng phải được reset về 0.

branch_count = int(input('Nhập số lượng chi nhánh: '))
class_count = int(input('Nhập số lớp học của mỗi chi nhánh: '))

for branch in range(1, branch_count + 1):
    print(f'\nChi nhánh {branch}')

    total_students = 0

    for classroom in range(1, class_count + 1):
        
        student_count = int(input(f'Nhập số học viên lớp {classroom}: '))
        total_students += student_count
    
    print(f'Chi nhánh {branch}: {total_students} học viên')