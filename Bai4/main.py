"""Chương trình menu dòng lệnh lộ trình tài xế Ahamove. Chạy: python main.py"""
from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình")
    print("2. Chèn điểm dừng")
    print("3. Xóa điểm dừng")
    print("4. Sắp lại lộ trình")
    print("5. Thoát")


def read_pos(prompt):
    """Đọc vị trí là số nguyên; không phải số nguyên báo ValueError("Vị trí phải là số nguyên")."""
    raw = input(prompt).strip()
    try:
        return int(raw)
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên")


def print_route(route):
    """In lộ trình dạng 1. A -> 2. B -> ..."""
    if not route:
        print("Lộ trình đang trống.")
        return
    parts = []
    for i in range(len(route)):
        parts.append(f"{i + 1}. {route[i]}")
    print(" -> ".join(parts))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    route = make_route()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print_route(route)

        elif choice == "2":
            try:
                pos = read_pos(f"Nhập vị trí chèn (1-{len(route) + 1}): ")
                name = input("Nhập tên điểm dừng: ")
                shifts = insert_stop(route, pos, name)
                print(f"Đã chèn vào vị trí {pos} (dịch {shifts} điểm).")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "3":
            try:
                pos = read_pos(f"Nhập vị trí xóa (1-{len(route)}): ")
                removed_name, shifts = remove_stop(route, pos)
                print(f"Đã xóa '{removed_name}' (dịch {shifts} điểm).")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "4":
            print("1. Đảo ngược toàn bộ lộ trình")
            print("2. Xoay lộ trình bắt đầu từ điểm thứ k")
            sub = input("Chọn (1/2): ").strip()
            try:
                if sub == "1":
                    swaps = reverse_route(route)
                    print(f"Đã đảo ngược ({swaps} lần đổi chỗ).")
                elif sub == "2":
                    k = read_pos(f"Nhập vị trí bắt đầu k (1-{len(route)}): ")
                    swaps = rotate_route(route, k)
                    print(f"Đã xoay ({swaps} lần đổi chỗ).")
                else:
                    print("Lựa chọn không hợp lệ.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "5":
            print("Chúc tài xế giao hàng thuận lợi!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()