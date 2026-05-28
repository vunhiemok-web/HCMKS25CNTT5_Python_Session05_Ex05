
# ## Input (Dữ liệu đầu vào)

# ### Menu chức năng

# Người dùng nhập lựa chọn menu:

# * Kiểu dữ liệu: `int`

# Các lựa chọn:

# 1. Nhập dữ liệu và xem báo cáo thống kê
# 2. Hiển thị hướng dẫn sử dụng
# 3. Thoát chương trình

# ### Dữ liệu chi nhánh và lớp học

# * Số lượng chi nhánh

#   * Kiểu dữ liệu: `int`

# * Số lượng lớp học của từng chi nhánh

#   * Kiểu dữ liệu: `int`

# * Số học viên của từng lớp

#   * Kiểu dữ liệu: `int`

# # Output (Dữ liệu đầu ra)

# ## Chức năng 1 — Báo cáo thống kê

# Hệ thống hiển thị:

# * Tổng số học viên của từng chi nhánh
# * Chi nhánh có tổng số học viên cao nhất
# * Danh sách các lớp có sĩ số dưới 10 học viên
# * Thông báo nếu không có lớp nào dưới 10 học viên

# Ví dụ:

# ```python
# Chi nhánh 1 có tổng 120 học viên
# Chi nhánh 2 có tổng 95 học viên

# Chi nhánh có số học viên cao nhất: Chi nhánh 1

# Các lớp dưới 10 học viên:
# - Chi nhánh 2 - Lớp 3: 8 học viên

# ## Chức năng 2 — Hướng dẫn sử dụng

# Hiển thị hướng dẫn nhập dữ liệu và quy tắc thống kê.

# Ví dụ:

# ```python
# 1. Nhập số lượng chi nhánh
# 2. Nhập số lớp học của từng chi nhánh
# 3. Nhập số học viên từng lớp
# 4. Hệ thống sẽ thống kê tự động
# ```

# ---

# ## Chức năng 3 — Thoát chương trình

# Hiển thị:

# ```python
# Thoát chương trình
# ```

# # 2. Đề xuất giải pháp

# ## Ý tưởng xử lý chương trình

# * Sử dụng vòng lặp `while True` để tạo menu chạy liên tục.
# * Người dùng chọn chức năng:

#   * Nếu chọn 1:

#     * Nhập dữ liệu chi nhánh và lớp học
#     * Thống kê dữ liệu
#   * Nếu chọn 2:

#     * Hiển thị hướng dẫn
#   * Nếu chọn 3:

#     * Thoát chương trình bằng `break`
#   * Nếu nhập sai:

#     * Thông báo lỗi và yêu cầu nhập lại menu

# ## Cách xử lý dữ liệu

# ### Thống kê tổng số học viên

# * Dùng biến `sum_student` để cộng số học viên của từng lớp trong chi nhánh.

# ### Tìm chi nhánh đông học viên nhất

# * Dùng biến:

# ```python
# max_student
# max_branch
# ```

# ### Kiểm tra lớp dưới 10 học viên

# * Khi nhập từng lớp:

#   * Nếu sĩ số < 10:

#     * Lưu thông tin lớp vào danh sách.

# ### Kiểm tra dữ liệu hợp lệ

# * Nếu số học viên âm:

# ```python
# Số học viên không được âm. Vui lòng nhập lại.
# ```

# * Tiếp tục yêu cầu nhập lại bằng `while True`.

# # 3. Thiết kế thuật toán (Pseudocode)

# ```python
# Bắt đầu chương trình

# Lặp vô hạn
#     Hiển thị menu

#     Nhập lựa chọn

#     Nếu lựa chọn == 1
#         Nhập số lượng chi nhánh

#         Khởi tạo:
#             max_student = 0
#             max_branch = 0
#             low_classes = []

#         Lặp qua từng chi nhánh
#             Nhập số lớp học

#             sum_student = 0

#             Lặp qua từng lớp
#                 Lặp đến khi nhập hợp lệ
#                     Nhập số học viên

#                     Nếu số học viên < 0
#                         Báo lỗi
#                     Ngược lại
#                         Thoát vòng lặp

#                 Cộng số học viên vào tổng chi nhánh

#                 Nếu số học viên < 10
#                     Lưu lớp vào danh sách lớp ít học viên

#             Hiển thị tổng số học viên chi nhánh

#             Nếu tổng chi nhánh > max_student
#                 Cập nhật max_student
#                 Cập nhật max_branch

#         Hiển thị chi nhánh có nhiều học viên nhất

#         Nếu có lớp dưới 10 học viên
#             Hiển thị danh sách lớp
#         Ngược lại
#             Hiển thị:
#             "Không có lớp nào dưới 10 học viên"

#     Ngược lại nếu lựa chọn == 2
#         Hiển thị hướng dẫn sử dụng

#     Ngược lại nếu lựa chọn == 3
#         Hiển thị:
#         "Thoát chương trình"
#         Kết thúc chương trình

#     Ngược lại
#         Hiển thị:
#         "Lựa chọn không hợp lệ. Vui lòng chọn lại."

# Kết thúc chương trình



def main():
    print("===== Menu =====")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Xem hướng dẫn sử dụng")
    print("3. Thoát chương trình")
    
    choice = int(input("Nhập lựa chọn của bạn: "))
    
    max_std = 0
    max_std_of_branch = ""
    sum_std_branch = ""
    list_class_cless_10 = ""
    match choice:
        case 1:
            num_branch = int(input("Nhập số lượng chi nhánh: "))
            if num_branch <= 0:
                print("Dữ liệu sai")
            else:
                for branch in range(1, num_branch + 1):
                    num_class = int(input(f"Nhập số lớp học của chi nhánh {branch}: "))
                    while True:
                        if num_class <= 0:
                            print("Dữ liệu phải lớn hơn 0")
                        else:
                            sum_std = 0
                            for classes in range(1, num_class + 1):
                                while True:
                                    num_std = int(input(f"Nhập số học viên lớp {classes}: "))
                                    if num_std < 0:
                                        print("Số học viên của một lớp không thể là số âm.")
                                    elif num_std < 10:
                                        sum_std += num_std
                                        list_class_cless_10 += f"Chi nhánh {branch} Lớp {classes} có: {num_std}\n"
                                        break
                                    else:
                                        sum_std += num_std
                                        break
                        sum_std_branch += f"Tổng học viên chi nhánh {branch} là: {sum_std}\n"
                        if max_std < sum_std:
                            max_std_of_branch = f"Chi nhánh có tổng số học viên cao nhất là chi nhánh {branch}"
                        break
            print("===== Tổng kết =====")
            print(sum_std_branch)
            print(max_std_of_branch)
            if list_class_cless_10 != "":
                print("Danh sách những lớp dưới 10 học viên")
                print(list_class_cless_10)
            else:
                print("Không có lớp nào dưới 10 học viên")
            
        case 2:
            print("Bạn nhập bàn phím 1 hoặc 2 hoặc 3.")
            print("Lưu ý: Không nhập ngoài 3 lựa chọn trên. Không nhập số âm. Hết!")
        case 3:
            print("Đã thoát!")
        case _:
            print("Vui lòng chỉ nhập 1, 2, 3!")
        
if __name__ == "__main__":
    main()