print("--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---")
for employee_number in range(1,4):
    is_valid = True
    working_days = int(input("Nhập số ngày công trong tháng:"))
    if working_days == 0:
        print("Cảnh cáo: nhân viên nghỉ cả tháng. khoogn xet duyệt thưởng.")
        is_valid = False
    if is_valid :
        print("--- Đang xử lý nhân viên số",employee_number,"---")
        bonus_amount = working_days * 200000
        print("Đã gửi email: Chúc mừng nhận được", bonus_amount,"VND tiền thưởng")
        print("-------------------------------------------\n")
