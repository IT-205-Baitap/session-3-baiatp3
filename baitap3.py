print("===== HỆ THỐNG KHỞI TẠO HỒ SƠ NHÂN SỰ =====")

for employee_number in range(1, 4):

    print(f"\n--- Đang xử lý nhân viên số {employee_number} ---")

    employee_id = input("Nhập mã nhân viên: ").strip()
    employee_name = input("Nhập họ và tên: ").strip()
    department = input("Nhập phòng ban: ").strip()

    if employee_id == "" or employee_name == "":

        print("\n[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ!")
        print("Hủy bỏ tạo hồ sơ cho nhân viên này.")

        continue

    print("\n===== HỒ SƠ NHÂN SỰ ĐIỆN TỬ =====")
    print("Mã nhân viên :", employee_id)
    print("Họ và tên    :", employee_name)
    print("Phòng ban    :", department)
    print("=================================")

print("\nĐã hoàn tất quá trình onboarding cho 3 nhân viên!")