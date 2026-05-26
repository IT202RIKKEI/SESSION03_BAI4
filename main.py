
print("---HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI---")

# cách 1

while True:
    new_employees_in_month: int = int(input("Mời bạn nhập vào số nhân sự mới trong tháng: "))
    
    if new_employees_in_month <= 0:
        print("Lỗi: không được nhập số từ 0 trở xuống!!")
        continue
    else:
        print(f"Đã ghi nhận thành công {new_employees_in_month} Nhân sự mới")
        break

# cách 2

while True:
    try:
        if new_employees_in_month <= 0:
            print("Lỗi: không được nhập số từ 0 trở xuống!!")
            continue
        else:
            print(f"Đã ghi nhận thành công {new_employees_in_month} Nhân sự mới")
            break

    except ValueError:
        print("không được nhập chuỗi")



# | Tiêu chí       | Giải pháp `if-else`  | Giải pháp `try-except` |
# | -------------- | -------------------- | ---------------------- |
# | Độ ngắn gọn    | Ngắn                 | Dài hơn một chút       |
# | Dễ hiểu        | Dễ đọc với người mới | Khó hơn nhẹ            |
# | Xử lý nhập chữ | Không xử lý được     | Có xử lý lỗi           |
# | Độ an toàn     | Trung bình           | Tốt hơn                |

# Chốt lựa chọn
# Mình chọn giải pháp try-except.
# Lý do:
# Chương trình an toàn hơn.
# Tránh bị crash khi người dùng nhập sai kiểu dữ liệu.
# Đây là cách xử lý chuẩn trong Python thực tế.