raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "
while True:
    try:
        print('\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====')
        print('1. Hiển thị chuỗi dữ liệu gốc')
        print('2. Chuẩn hóa dữ liệu và in báo cáo')
        print('3. Tìm kiếm nhân viên theo mã ID')
        print('4. Thoát chương trình')

        choice = input('Nhập lựa chọn của bạn: ')
        if choice == "1":
            print("\n=== Chuỗi dữ liệu gốc ===")
            print(raw_data)

        elif choice == "2":
            print("\n"+"="*65)
            print(f"{'MÃ NV':<10} | {'HỌ VÀ TÊN':<20} | {'SỐ ĐIỆN THOẠI':<15} | {'PHÒNG BAN':<10}")
            print("="*65)

            employees = raw_data.split("|")
            for emp in employees:
                fields = emp.split(";")

                emp_id = fields[0].upper().strip()
                emp_name = fields[1].title().strip()
                dept = fields[3].upper().strip()

                phone_raw = fields[2].strip().replace("-", "")
                if phone_raw.isdigit():
                    phone_display = "******" + phone_raw[-4:]
                else:
                    phone_display = 'Invalid Format'
                
                print(f"{emp_id:<10} | {emp_name:<20} | {phone_display:<15} | {dept:<10}")
                print("="*65)
        
        elif choice == "3":
            print("\n=== TÌM KIẾM NHÂN VIÊN ===")
            search_id = input("Nhập mã nhân viên cần tìm: ")
            search_id_clean = search_id.strip().upper()

            found = False
            employees = raw_data.split("|")
            for emp in employees:
                fields = emp.split(";")
                emp_id = fields[0].strip().upper()
            
                if emp_id == search_id_clean:
                    name = fields[1].strip().title()
                    dept = fields[3].strip().upper()
                    
                    phone_raw = fields[2].strip().replace("-", "")
                    if phone_raw.isdigit():
                        phone_display = "******" + phone_raw[-4:]
                    else:
                        phone_display = "Invalid Format"
                    
                    print("\n[KẾT QUẢ TÌM THẤY]")
                    print(f" Mã nhân viên: {emp_id}")
                    print(f" Họ và tên:    {name}")
                    print(f" Số điện thoại: {phone_display}")
                    print(f" Phòng ban:    {dept}")
                    found = True
                    break  
                    
            if not found:
                print("Không tìm thấy nhân viên !")
                
        elif choice == "4":
            print("\nThoát chương trình")
            break  
            
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

    except ValueError:
        print('Vui lòng nhập từ 1->4 !')

