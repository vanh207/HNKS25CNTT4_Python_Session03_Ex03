import random
""" 
    Phân tích:
    Input:
        + Mã nhân viên: employee_code
        + Họ và tên nhân viên: employee_name 
        + Phòng ban công tác: IT, Marketing, Kế toán
        + count đếm số lượng nhân viên trong công ty
    output:
        + Thông tin nhân viên
    
        Luồng:
            + Nếu dữ liệu trống hoặc dữ liệu rác
            => Sẽ cảnh cáo dỏ cho người dùng 
        +  Tất cả đều sử dụng while với điều kiện đúng
    Code:
"""

LINE = "="*67
COUNT = 3
success_count = 0
while success_count < COUNT:
    print(LINE)
    print("Đang sử lý thông tin của nhân viên thứ", success_count+1)
    employee_code = f"DEV{random.randint(100, 999)}"

    employee_name = input("Vui lòng nhập tên nhân viên: ")

    department_name  = input("Vui lòng nhập phòng ban định công tác: ")

    if( (not employee_name.strip()) or (not department_name.strip())):
        print(LINE)
        print("[CẢNH CÁO] Dữ liệu tên hoặc mã không hợp lệ ! hủy bỏ tạo hồ sơ cho nhân viên này ")
        if(not employee_name.strip()):
            print("Tên nhân viên không được để trống !")
        if(not department_name.strip()):
            print("Tên văn phòng không được để trống !")

        print(LINE)

    else:
        print(LINE)
        print("--- PHIẾU HỒ SƠ --- \n")
        print(
            f"Mã nhân viên  : {employee_code} \n"
            f"Tên nhân viên : {employee_name} \n"
            f"Tên văn phòng : {department_name} \n"
        )
        print(LINE)
        success_count += 1
    