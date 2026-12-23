
"""Chương trình menu thứ tự lên máy bay Vietjet Air."""

from len_may_bay import make_passengers, check_in, boarding_order, board


def show_menu():
    """In menu chính."""
    print()
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")


def show_passengers(passengers):
    """Hiển thị danh sách hành khách."""
    if not passengers:
        print("Không còn khách chờ")
        return

    for index, passenger in enumerate(passengers, 1):
        ticket, group, seat = passenger
        print(
            f"{index}. {ticket} | {group} | ghế {seat}"
        )


def main():
    """Chạy chương trình menu."""
    passengers = make_passengers()

    while True:
        show_menu()

        try:
            choice = input("Chọn chức năng (1-4): ").strip()

            if choice == "1":
                ordered = boarding_order(passengers)
                show_passengers(ordered)

            elif choice == "2":
                try:
                    ticket = input("Mã vé: ")
                    group = input(
                        "Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): "
                    )
                    seat = input("Ghế: ")

                    result = check_in(
                        passengers, ticket, group, seat
                    )

                    print("Đã check-in " + result)

                except ValueError as error:
                    print("Lỗi: " + str(error))

            elif choice == "3":
                try:
                    k = input("Số khách cần mời: ")
                    boarded = board(passengers, k)

                    print("Mời lên máy bay: " + ", ".join(boarded))

                except ValueError as error:
                    print("Lỗi: " + str(error))

            elif choice == "4":
                print(
                    "Còn %d khách chờ. Tạm biệt!" % len(passengers)
                )
                break

            else:
                print(
                    "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
                )

        except EOFError:
            print(
                "Còn %d khách chờ. Tạm biệt!" % len(passengers)
            )
            break


if __name__ == "__main__":
    main()
