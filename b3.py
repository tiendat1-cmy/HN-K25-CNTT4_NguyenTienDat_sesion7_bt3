raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "
while True :
    print("===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4.Thoát chương trình")

    choice = input("Nhập lựa chọn: ")
    if choice.isdigit() == False:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    # chức năng 1 in toàn bộ chuỗi
    if choice == "1" :
        print("\n Hiển thị dữ liệu gốc: ")
        print(raw_data)
    # chức năng 2 chuẩn hóa dữ liệu 
    elif choice == "2" :
        print("-- Báo cáo nhân viên --")
        # tách nhân viên 
        employees = raw_data.split("|")
        for emp in employees:
            # tách thông tin 
            parts = emp.split(";")
            # chuẩn hóa dữ liệu
            emp_id = parts[0].strip().upper()
            name = parts[1].strip().title()
            phone = parts[2].strip()
            phone = phone.replace("-", "")
            # số điện thoại 
            if phone.isdigit():
                phone = "******" + phone[-4:]
            else:
                phone = "Invalid Format"

            department = parts[3].strip().upper()
            print(
                f"{emp_id:<12}"
                f"{name:<25}"
                f"{phone:<20}"
                f"{department}"
            )  
    elif choice == "3" :
        search_id = input("Nhập mã id cần tìm :")
        search_id = search_id.strip().upper()
        found = False
        employees = raw_data.split("|")
        for emp in employees:
            parts = emp.split(";")
            emp_id = parts[0].strip().upper()
            name = parts[1].strip().title()
            phone = parts[2].strip()
            phone = phone.replace("-", "")

            if phone.isdigit():
                phone = "******" + phone[-4:]
            else:
                phone = "Invalid Format"

            department = parts[3].strip().upper()
            # kiểm tra trùng id
            if emp_id == search_id:

                found = True

                print("\nTìm thấy nhân viên:")
                print("ID:", emp_id)
                print("Tên:", name)
                print("SĐT:", phone)
                print("Phòng ban:", department)

        if found == False:
                print("Không tìm thấy nhân viên")  
    elif choice == "4" :
        print("Thoát chương trình")
        break
    else :
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")