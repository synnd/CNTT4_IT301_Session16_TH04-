"""Chương trình menu Vietjet Air."""

from len_may_bay import (
    make_passengers,
    check_in,
    boarding_order,
    board
)


def show_menu():
    """In menu chính."""
    print()
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")


def main():
    passengers = make_passengers()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-4): ").strip()

        match choice:

            # Chức năng 1: Xem thứ tự lên máy bay
            case "1":
                ordered = boarding_order(passengers)

                if len(ordered) == 0:
                    print("Không còn khách chờ")
                else:
                    for i, passenger in enumerate(ordered, start=1):
                        ticket, group, seat = passenger

                        print(
                            f"{i}. {ticket} | {group} | ghế {seat}"
                        )

            # Chức năng 2: Check-in
            case "2":
                ticket = input("Mã vé: ")
                group = input(
                    "Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): "
                )
                seat = input("Ghế: ")

                try:
                    new_ticket = check_in(
                        passengers, ticket, group, seat
                    )

                    print(f"Đã check-in {new_ticket}")

                except ValueError as e:
                    print(f"Lỗi: {e}")

            # Chức năng 3: Mời khách lên máy bay
            case "3":
                k_text = input("Số khách muốn mời: ")

                try:
                    tickets = board(passengers, k_text)

                    print(
                        "Mời lên máy bay: " + ", ".join(tickets)
                    )

                except ValueError as e:
                    print(f"Lỗi: {e}")

            # Chức năng 4: Thoát
            case "4":
                print("Đã thoát chương trình.")
                break

            # Lựa chọn sai
            case _:
                print(
                    "Lựa chọn không hợp lệ, vui lòng nhập 1, 2, 3 hoặc 4."
                )


if __name__ == "__main__":
    main()