"""Chương trình menu dòng lệnh quét vé Lotte Cinema. Chạy: python main.py"""
from quet_ve import make_show, scan, refund, arrived_line, not_arrived


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LOTTE CINEMA - SOÁT VÉ =====")
    print("1. Quét vé")
    print("2. Hoàn vé")
    print("3. Thống kê suất chiếu")
    print("4. Thoát")


def show_stats(tickets, scanned):
    """Menu phụ của chức năng 3: số khách đã vào hoặc danh sách vé chưa vào."""
    print("1. Số khách đã vào  2. Vé chưa vào")
    way = input("Chọn thống kê: ").strip()
    if way == "1":
        print(arrived_line(tickets, scanned))
    elif way == "2":
        waiting = not_arrived(tickets, scanned)
        print("Chưa vào: %s" % (", ".join(waiting) if waiting else "không có"))
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    tickets = make_show()   # mã vé -> ghế, theo thứ tự bán
    scanned = set()         # mã vé đã quét
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
            if choice == "1":
                seat = scan(tickets, scanned, input("Mã vé: "))
                print("Mời vào, ghế %s." % seat)
            elif choice == "2":
                seat = refund(tickets, scanned, input("Mã vé: "))
                print("Đã hoàn vé, ghế %s được mở bán lại." % seat)
            elif choice == "3":
                show_stats(tickets, scanned)
            elif choice == "4":
                print("%s. Đóng cửa phòng chiếu!" % arrived_line(tickets, scanned))
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as error:
            print("Lỗi: %s" % error)
        except EOFError:
            break  # hết dữ liệu nhập thì thoát, không báo lỗi


if __name__ == "__main__":
    main()