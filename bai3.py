# Hệ thống in sơ đồ chỗ học

# Nhập số lượng phòng học
num_rooms = int(input("Nhập số lượng phòng học: "))

# Kiểm tra số lượng phòng hợp lệ
if num_rooms <= 0:
    print("Số lượng phòng học không hợp lệ")
else:
    for i in range(num_rooms):
        rows = int(input(f"Nhập số hàng ghế cho phòng {i+1}: "))
        cols = int(input(f"Nhập số ghế mỗi hàng cho phòng {i+1}: "))

        # Kiểm tra dữ liệu phòng học
        if rows <= 0 or cols <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue

        # Kiểm tra phòng quá lớn
        if rows > 10 or cols > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break

        # In sơ đồ chỗ ngồi
        for _ in range(rows):
            print("*" * cols)
