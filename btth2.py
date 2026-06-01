saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    choice = input(f"""\n\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====
                   
1. Xem danh sách sổ tiết kiệm
2. Mở sổ tiết kiệm mới
3. Cập nhật thông tin sổ tiết kiệm
4. Tất toán hoặc xóa sổ tiết kiệm
5. Tính lãi dự kiến khi đến hạn
6. Kiểm tra điều kiện rút trước hạn
7. Thoát chương trình

Mời bạn chọn chức năng (1-7): """)

    if not choice.isdigit():
        print("Lua chon khong hop le!")
        continue

    choice = int(choice)

    match choice:
        case 1:
            print("Danh sách sổ tiết kiệm:")
            for i, stk in enumerate(saving_accounts, 1):
                print(f"{i}. Mã sổ: {stk.get("account_id")} | Khách hàng: {stk.get("customer_name")} | Số tiền gửi: {stk.get("balance")} | Kỳ hạn: {stk.get("term_months")} tháng | Lãi suất: {stk.get("interest_rate")} %/năm | Trạng thái: {stk.get("status")}")
                
        case 2:
            input_code_stk = input("Nhập mã sổ tiết kiệm: ").strip().upper()
            for code_stk in saving_accounts:
                if code_stk.get("account_id") == input_code_stk:
                    print("Ma so bi trung")
                    break
            else:
                input_name = input("Nhập tên khách hàng: ")
                if input_name == "":
                    print("Ten khach hang khong duoc de trong")
                    continue
                input_price = input("Nhập số tiền gửi: ")
                input_khgtt = input("Nhập kỳ hạn gửi theo tháng: ")
                if int(input_khgtt) <= 0 and int(input_price) <= 0:
                    print("So tien gui or ky han gui phai la so nguyen duong")
                    continue
                input_lsn = input("Nhập lãi suất năm: ")
                if float(input_lsn) <= 0:
                    print("Lai suat nam phai lon hon 0")
                    continue
                saving_accounts.append({
                    "account_id": input_code_stk,
                    "customer_name": input_name,
                    "balance": int(input_price),
                    "term_months": int(input_khgtt),
                    "interest_rate": float(input_lsn),
                    "status": "active"
                })

        case 3:
            input_code_stk_update = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()
            for code_stk in saving_accounts:
                if code_stk.get("account_id") == input_code_stk_update:
                    if code_stk.get("status") == "active":
                        input_new_name = input("Nhap ten khach hang moi: ")
                        if input_new_name == "":
                            print("ten khach hang moi khong duoc de trong")
                            break
                        input_new_stg = input("Nhap so tien gui moi: ")
                        input_new_khm = input("Nhap ky han moi gui theo thang: ")
                        if not input_new_stg.isdigit() or not input_new_khm.isdigit():
                            print("So tien gui or ky han gui phai la so")
                            break
                        elif int(input_new_stg) <= 0 or int(input_new_khm) <= 0:
                            print("So tien gui or ky han gui phai la so nguyen duong")
                            break
                        input_new_lsn = input("Nhap lai suat nam moi: ")
                        try:
                            input_new_lsn = float(input_new_lsn)
                            if input_new_lsn <= 0:
                                print("So tien gui phai la so nguyen duong")
                                break
                        except ValueError:
                            print("Lai suat nam moi phai la so")
                            break
                        code_stk["customer_name"] = input_new_name
                        code_stk["balance"] = int(input_new_stg)
                        code_stk["term_months"] = int(input_new_khm)
                        code_stk["interest_rate"] = input_new_lsn
                        print("Cap nhat thanh cong")
                    elif code_stk.get("status") == "closed":
                        print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
                    break
            else:
                print("Khong tim thay ma stk can cap nhat")
        case 4:
            input_code_ckt = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()
            for code_stk in saving_accounts:
                if code_stk.get("account_id") == input_code_ckt:
                    code_stk["status"] = "closed"
                    print("Da ket toan")
                    break
            else:
                print("Khong tim thay ma stk can ket toan")
        case 5:
            input_code_stk = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()
            for code_stk in saving_accounts:
                if code_stk.get("account_id") == input_code_stk:
                    if code_stk.get("status") == "active":
                        tl = (((code_stk.get("balance") * code_stk.get("interest_rate")) / 100) * (code_stk.get("term_months") / 12))
                        total_kdh = code_stk.get("balance") + tl
                        print(f"Tien lai: {int(tl)}\nTong tien nhan khi den han: {int(total_kdh)}")
                    else:
                        print("So tiet kiem khong phai trang thai 'active'")    
                    break
            else:
                print("Khong tim thay so tiet kiem")

        case 6:
            input_code_stk = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()
            for code_stk in saving_accounts:
                if code_stk.get("account_id") == input_code_stk:
                    input_sttg = int(input("Nhập số tháng thực gửi: "))
                    if code_stk.get("status") == "active" and input_sttg > 0:
                        if input_sttg < code_stk.get("term_months"):
                            tlth = (((code_stk.get("balance") * 0.5) / 100) * (input_sttg / 12))
                            tttn = code_stk.get("balance") + tlth
                            print(f"Tiền lãi thực nhận: {int(tlth)}\nTổng tiền thực nhận: {int(tttn)}")
                        elif input_sttg == code_stk.get("term_months"):
                            tl = (((code_stk.get("balance") * code_stk.get("interest_rate")) / 100) * (code_stk.get("term_months") / 12))
                            total_kdh = code_stk.get("balance") + tl
                            print(f"Tien lai: {int(tl)}\nTong tien nhan khi den han: {int(total_kdh)}")
                    else:
                        print("Khong hop le")
                    break
            else:
                print("Khong tim thay so tiet kiem")
        
        case 7:
            print("Thoat chuong trinh")
            break

        case _:
            print("khong hop le, vui long nhap lai")