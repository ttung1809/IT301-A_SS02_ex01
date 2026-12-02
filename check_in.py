import check_in


MAIN_MENU = """===== VIETJET VJ123 - QUẦY CHECK-IN =====
1. Xem danh sách hành khách
2. Check-in hành khách
3. Tra cứu mã đặt chỗ
4. Thống kê hành lý
5. Thoát"""


def handle_view(passengers):
    """Xử lý chức năng 1 - xem danh sách."""
    print("1. Toàn bộ  2. k người đầu  3. k người cuối")
    mode = input("Chọn cách xem: ").strip()

    if mode not in ("1", "2", "3"):
        print("Lựa chọn không hợp lệ.")
        return

    if mode == "1":
        for line in check_in.display_passengers(passengers, "all"):
            print(line)
        print(f"Tổng: {len(passengers)} hành khách")
        return

    k_text = input("Số hành khách: ").strip()
    if not k_text.isdigit() or int(k_text) <= 0:
        print("Lỗi: Số hành khách phải là số nguyên dương")
        return

    k = int(k_text)
    mode_name = "first" if mode == "2" else "last"

    for line in check_in.display_passengers(passengers, mode_name, k):
        print(line)


def handle_check_in(passengers):
    """Xử lý chức năng 2 - check-in hành khách."""
    code = input("Mã đặt chỗ: ")
    name = input("Họ tên: ")
    luggage = input("Hành lý ký gửi (kg): ")

    message = check_in.check_in(passengers, code, name, luggage)
    print(message)


def handle_search(passengers):
    """Xử lý chức năng 3 - tra cứu mã đặt chỗ."""
    print("1. Tìm tuần tự  2. Tìm có dừng sớm")
    mode = input("Chọn cách tìm: ").strip()

    if mode not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    code = input("Mã đặt chỗ: ")

    if mode == "1":
        print(check_in.search_sequential(passengers, code))
    else:
        print(check_in.search_early_stop(passengers, code))


def handle_luggage_statistics(passengers):
    """Xử lý chức năng 4 - thống kê hành lý."""
    total, over_20 = check_in.luggage_statistics(passengers)
    print(f"Tổng hành lý: {total} kg")
    print(f"Số hành khách vượt 20 kg: {over_20}")


def main():
    passengers = check_in.make_passengers()

    while True:
        print(MAIN_MENU)
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            handle_view(passengers)
        elif choice == "2":
            handle_check_in(passengers)
        elif choice == "3":
            handle_search(passengers)
        elif choice == "4":
            handle_luggage_statistics(passengers)
        elif choice == "5":
            print("Đóng quầy check-in. Chúc chuyến bay tốt đẹp!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            print()
            continue

        print()


if __name__ == "__main__":
    main()