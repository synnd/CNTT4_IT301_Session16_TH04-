"""Thứ tự lên máy bay Vietjet Air."""

import re

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Danh sách hành khách ban đầu."""
    return [
        ["VJ1001", "Thường", "12C"],
        ["VJ1002", "SkyBoss", "2A"],
        ["VJ1003", "Thường", "31F"],
        ["VJ1004", "Hỗ trợ đặc biệt", "18B"],
        ["VJ1005", "Thường", "31A"],
        ["VJ1006", "SkyBoss", "1C"]
    ]


def parse_seat(text):
    """Kiểm tra ghế, trả về (hàng, chữ ghế)."""

    cleaned = str(text).strip().upper()

    match = re.fullmatch(r"([0-9]{1,2})([A-F])", cleaned)

    if not match:
        raise ValueError(
            "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F"
        )

    row = int(match.group(1))
    letter = match.group(2)

    if not (1 <= row <= 40):
        raise ValueError( "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F" )

    return row, letter


def group_rank(name):
    """Trả về thứ tự ưu tiên của nhóm."""

    clean_name = str(name).strip().casefold()

    for i, group in enumerate(GROUPS):
        if clean_name == group.casefold():
            return i

    raise ValueError( "Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường" )
def check_in(passengers, ticket, group, seat):
    """Kiểm tra và thêm hành khách check-in."""

    # 1. Kiểm tra mã vé
    clean_ticket = str(ticket).strip().upper()

    if not re.fullmatch(r"VJ[0-9]{4}", clean_ticket):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    # 2. Kiểm tra mã vé trùng
    for passenger in passengers:
        if passenger[0].strip().upper() == clean_ticket:
            raise ValueError(f"Hành khách đã check-in: {clean_ticket}")

    # 3. Kiểm tra nhóm
    rank = group_rank(group)
    clean_group = GROUPS[rank]

    # 4. Kiểm tra ghế
    row, letter = parse_seat(seat)
    clean_seat = f"{row}{letter}"

    # 5. Kiểm tra ghế trùng
    for passenger in passengers:
        old_row, old_letter = parse_seat(passenger[2])

        if (old_row, old_letter) == (row, letter):
            raise ValueError(f"Ghế {clean_seat} đã có người")

    # 6. Thêm hành khách
    passengers.append([clean_ticket, clean_group, clean_seat])

    return clean_ticket


def _passenger_key(passenger):
    """Tạo khóa so sánh để xếp thứ tự lên máy bay."""

    rank = group_rank(passenger[1])
    row, letter = parse_seat(passenger[2])

    return (rank, -row, letter)


def boarding_order(passengers):
    """Insertion Sort trên bản sao, không sửa danh sách gốc."""

    # Sao chép từng hành khách
    result = [p[:] for p in passengers]

    # Insertion Sort
    for i in range(1, len(result)):

        current = result[i]
        current_key = _passenger_key(current)

        j = i - 1

        while j >= 0 and _passenger_key(result[j]) > current_key:
            result[j + 1] = result[j]
            j -= 1

        result[j + 1] = current

    return result


def board(passengers, k_text):
    """Mời k khách đầu lên máy bay và xóa khỏi danh sách chờ."""

    n = len(passengers)

    # Kiểm tra số khách
    try:
        cleaned = str(k_text).strip()

        if not re.fullmatch(r"[+-]?[0-9]+", cleaned):
            raise ValueError

        k = int(cleaned)

    except (ValueError, TypeError):
        raise ValueError(f"Số khách phải từ 1 đến {n}")

    if not (1 <= k <= n):
        raise ValueError(f"Số khách phải từ 1 đến {n}")

    # Lấy k khách đầu theo thứ tự lên máy bay
    ordered = boarding_order(passengers)
    invited = ordered[:k]

    tickets = [p[0] for p in invited]

    # Xóa những khách đã được mời khỏi danh sách gốc
    for ticket in tickets:
        for i in range(len(passengers)):
            if passengers[i][0] == ticket:
                del passengers[i]
                break

    return tickets