for i in range(1, 4):
    print("\nTiến trình tiếp nhận nhân sự thứ", i, "/ 3:")
    
    employee_id = input(" - Nhập Mã nhân viên: ")
    full_name = input(" - Nhập Họ và tên nhân viên: ")
    department = input(" - Nhập Phòng ban công tác: ")
    
    
    if employee_id == "" or full_name == "" or employee_id.isspace() or full_name.isspace():
        print("LOI: định dạng")
    else:
        print("--phiếu hồ sơ--")
        print(f" Ma so nhân vien :{employee_id}")
        print(f" Họ và tên:{full_name}")
        print(f" Bộ phận:{department}")
# phân tích : 
# dữ liệu đàu vào 
# mã nhân viên sẽ để string do có thể mã là chữ và số 
# tên cũng là string 
# department là phòng công tác cũng v

