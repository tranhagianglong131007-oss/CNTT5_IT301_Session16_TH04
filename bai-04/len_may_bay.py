"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    raw = text.strip().upper()
    if len(raw) < 2:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row_text = raw[:-1]
    letter = raw[-1]
    if not (row_text.isascii() and row_text.isdigit()) or letter not in "ABCDEF":
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row = int(row_text)
    if not (1 <= row <= 40):
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    return (row, letter)


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    normalized = name.strip().lower()
    for rank, group in enumerate(GROUPS):
        if group.lower() == normalized:
            return rank
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def boarding_key(passenger):
    """Tạo khóa so sánh 3 tiêu chí: (hạng nhóm tăng, -hàng ghế giảm, chữ ghế tăng)."""
    row, letter = parse_seat(passenger[2])
    return (group_rank(passenger[1]), -row, letter)


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    ticket_code = ticket.strip().upper()
    if len(ticket_code) != 6 or not ticket_code.startswith("VJ") or not (ticket_code[2:].isascii() and ticket_code[2:].isdigit()):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    for existing in passengers:
        if existing[0] == ticket_code:
            raise ValueError(f"Hành khách đã check-in: {ticket_code}")

    rank = group_rank(group)
    group_name = GROUPS[rank]
    row, letter = parse_seat(seat)
    seat_code = f"{row}{letter}"

    for existing in passengers:
        if existing[2] == seat_code:
            raise ValueError(f"Ghế {seat_code} đã có người")

    passengers.append([ticket_code, group_name, seat_code])
    return ticket_code


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    result = [item[:] for item in passengers]
    for i in range(1, len(result)):
        current = result[i]
        current_key = boarding_key(current)
        j = i - 1
        while j >= 0 and boarding_key(result[j]) > current_key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    total = len(passengers)
    try:
        k = int(k_text.strip())
    except ValueError:
        raise ValueError(f"Số khách phải từ 1 đến {total}")
    if not (1 <= k <= total):
        raise ValueError(f"Số khách phải từ 1 đến {total}")

    ordered = boarding_order(passengers)
    invited_tickets = [item[0] for item in ordered[:k]]
    passengers[:] = [item for item in passengers if item[0] not in invited_tickets]
    return invited_tickets
