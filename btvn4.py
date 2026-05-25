# input: qty
# output: thông tin phiếu đăng kí

# giải pháp: ép kiểu int cho total ticket, sử dụng split, xử lí các bẫy cònlai

print("===== HỆ THỐNG XỬ LÝ PHIẾU ĐĂNG KÝ HỌC VIÊN =====")

while True:
    qty = input("Nhập số lượng phiếu đăng ký cần xử lý: ").strip()

    if not qty.isdigit():
        print("Số lượng phiếu đăng ký không hợp lệ")
        print("Chương trình kết thúc.")
        break

    total_tickets = int(qty)

    if total_tickets <= 0:
        print("Số lượng phiếu đăng ký không hợp lệ")
        print("Chương trình kết thúc.")
        break

    for i in range(total_tickets):
        print(f"--- Nhập dữ liệu cho phiếu thứ {i + 1} ---")
        raw_ticket_data = input("Nhập chuỗi thông tin (Họ tên | Khóa học | Mã HV | Email): ")
        
        split_fields = raw_ticket_data.split("|")

        if len(split_fields) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

        student_name = split_fields[0].strip().title()
        course_name = split_fields[1].strip().title()
        student_code = split_fields[2].strip().upper()
        student_email = split_fields[3].strip().lower()

        if "@" not in student_email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue

        if len(student_code) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue
        
        course_code_format = course_name.upper().replace(" ", "-")
        confirmation_code = f"{student_code}_{course_code_format}"

        print("===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print(f"Học viên: {student_name}")
        print(f"Khóa học: {course_name}")
        print(f"Mã học viên: {student_code}")
        print(f"Email: {student_email}")
        print(f"Mã xác nhận: {confirmation_code}")