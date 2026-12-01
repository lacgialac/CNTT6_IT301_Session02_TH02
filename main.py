"""Chương trình menu dòng lệnh bảng doanh số TGDĐ. Chạy: python main.py"""
from doanh_so import (make_staff, format_staff, add_sales, remove_staff, ranking, best_and_worst,
                      count_kpi, average_sales)

EMPTY = "Chưa có nhân viên nào."


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
    print("1. Xem bảng doanh số")
    print("2. Cập nhật nhân viên")
    print("3. Cao nhất và thấp nhất")
    print("4. Thống kê")
    print("5. Thoát")


def print_rows(rows):
    """In mỗi nhân viên một dòng có số thứ tự."""
    for index, member in enumerate(rows, 1):
        print(f"{index}. {format_staff(member)}")


def view_menu(staff):
    """Chức năng 1, menu phụ: 1 theo thứ tự trong bảng, 2 xếp hạng doanh số giảm dần."""
    if len(staff) == 0:
        print(EMPTY)
        return
    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
    choice = input("Chọn cách xem: ").strip()
    if choice == "1":
        print_rows(staff)
    elif choice == "2":
        print_rows(ranking(staff))
    else:
        print("Lựa chọn không hợp lệ.")


def best_menu(staff):
    """Chức năng 3: in nhân viên cao nhất và thấp nhất."""
    if len(staff) == 0:
        print(EMPTY)
        return
    top, bottom = best_and_worst(staff)
    print(f"Cao nhất: {format_staff(top)}")
    print(f"Thấp nhất: {format_staff(bottom)}")


def update_menu(staff):
    """Chức năng 2, menu phụ: 1 cộng doanh số đơn mới, 2 xóa nhân viên nghỉ việc."""
    print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
    choice = input("Chọn thao tác: ").strip()
    if choice == "1":
        code = input("Mã nhân viên: ")
        amount_text = input("Doanh số đơn mới (triệu): ")
        try:
            member = add_sales(staff, code, amount_text)
        except ValueError as error:
            print(f"Lỗi: {error}")
            return
        print(f"Đã cập nhật: {format_staff(member)}")
    elif choice == "2":
        code = input("Mã nhân viên: ")
        try:
            member = remove_staff(staff, code)
        except ValueError as error:
            print(f"Lỗi: {error}")
            return
        print(f"Đã xóa {member[0]} - {member[1]}. Còn {len(staff)} nhân viên.")
    else:
        print("Lựa chọn không hợp lệ.")


def stats_menu(staff):
    """Chức năng 4, menu phụ: 1 đếm nhân viên đạt KPI (hỏi ngưỡng), 2 doanh số trung bình."""
    if len(staff) == 0:
        print(EMPTY)
        return
    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
    choice = input("Chọn thống kê: ").strip()
    if choice == "1":
        threshold_text = input("Ngưỡng KPI (triệu): ")
        try:
            count = count_kpi(staff, threshold_text)
        except ValueError as error:
            print(f"Lỗi: {error}")
            return
        print(f"Đạt KPI {threshold_text.strip()} triệu: {count}/{len(staff)} nhân viên.")
    elif choice == "2":
        average = average_sales(staff)
        print(f"Doanh số trung bình: {average:.1f}".replace(".", ",") + " triệu.")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    staff = make_staff()
    actions = {"1": view_menu, "2": update_menu, "3": best_menu, "4": stats_menu}
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "5":
                print("Đã chốt bảng doanh số. Tạm biệt!")
                break
            if choice in actions:
                actions[choice](staff)
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except EOFError:
            break


if __name__ == "__main__":
    main()
