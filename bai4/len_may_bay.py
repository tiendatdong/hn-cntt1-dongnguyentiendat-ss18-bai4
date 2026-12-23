
"""Thứ tự lên máy bay của Vietjet Air."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Dữ liệu mẫu theo thứ tự check-in."""
    return [
        ["VJ1001", "Thường", "12C"],
        ["VJ1002", "SkyBoss", "2A"],
        ["VJ1003", "Thường", "31F"],
        ["VJ1004", "Hỗ trợ đặc biệt", "18B"],
        ["VJ1005", "Thường", "31A"],
        ["VJ1006", "SkyBoss", "1C"]
    ]


def parse_seat(text):
    """Kiểm tra và chuẩn hóa thông tin ghế."""
    import re

    seat = str(text).strip().upper()
    match = re.fullmatch(r"([1-9]|[1-3][0-9]|40)([A-F])", seat)

    if not match:
        raise ValueError(
            "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F"
        )

    return int(match.group(1)), match.group(2)


def group_rank(name):
    """Trả về thứ tự ưu tiên của nhóm."""
    group = str(name).strip().casefold()

    for index, item in enumerate(GROUPS):
        if item.casefold() == group:
            return index

    raise ValueError(
        "Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường"
    )


def check_in(passengers, ticket, group, seat):
    """Kiểm tra và thêm hành khách vào danh sách."""
    ticket = str(ticket).strip().upper()

    if len(ticket) != 6 or ticket[:2] != "VJ" or not ticket[2:].isdigit():
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    for passenger in passengers:
        if passenger[0].upper() == ticket:
            raise ValueError("Hành khách đã check-in: " + ticket)

    rank = group_rank(group)
    group_name = GROUPS[rank]

    row, letter = parse_seat(seat)
    seat_name = str(row) + letter

    for passenger in passengers:
        if passenger[2].upper() == seat_name:
            raise ValueError("Ghế " + seat_name + " đã có người")

    passengers.append([ticket, group_name, seat_name])

    return ticket


def boarding_order(passengers):
    """Sắp xếp bản sao bằng Insertion Sort."""
    result = [passenger[:] for passenger in passengers]

    for i in range(1, len(result)):
        current = result[i]
        current_row, current_letter = parse_seat(current[2])

        current_key = (
            group_rank(current[1]),
            -current_row,
            current_letter
        )

        j = i - 1

        while j >= 0:
            previous = result[j]
            previous_row, previous_letter = parse_seat(previous[2])

            previous_key = (
                group_rank(previous[1]),
                -previous_row,
                previous_letter
            )

            if previous_key <= current_key:
                break

            result[j + 1] = result[j]
            j -= 1

        result[j + 1] = current

    return result


def board(passengers, k_text):
    """Mời k hành khách đầu tiên lên máy bay."""
    try:
        k = int(str(k_text).strip())
    except (ValueError, TypeError):
        raise ValueError(
            "Số khách phải từ 1 đến " + str(len(passengers))
        )

    if k < 1 or k > len(passengers):
        raise ValueError(
            "Số khách phải từ 1 đến " + str(len(passengers))
        )

    ordered = boarding_order(passengers)
    boarded = [passenger[0] for passenger in ordered[:k]]

    boarded_set = set(boarded)
    passengers[:] = [
        passenger for passenger in passengers
        if passenger[0] not in boarded_set
    ]

    return boarded
