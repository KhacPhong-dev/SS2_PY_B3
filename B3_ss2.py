print("=== PHÂN LUỒNG BỆNH NHÂN ===")

# NHẬP DỮ LIỆU
name = input("Nhập họ tên bệnh nhân: ")
age = int(input("Nhập tuổi: "))

# KIỂM TRA LỖI (EDGE CASES)
if name.strip() == "" or age < 0 or age > 150:
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
else:
    # PHÂN LOẠI
    if age < 6:
        result = "ƯU TIÊN: Bệnh nhi - Chuyển phòng Nhi."
    elif age >= 80:
        result = "ƯU TIÊN: Người cao tuổi - Chuyển Lão khoa."
    else:
        result = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự."

    # IN PHIẾU
    print("\n--- PHIẾU KHÁM BỆNH ---")
    print("Họ tên:", name)
    print("Tuổi:", age)
    print("Kết quả:", result)