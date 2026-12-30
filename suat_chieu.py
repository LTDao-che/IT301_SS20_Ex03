"""Lịch suất chiếu trong ngày của CGV: xem theo nhiều tiêu chí bằng sorted và khóa tuple, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã, phim, giờ, phòng, ghế trống] theo thứ tự lên lịch."""
    return [["S01", "Lật Mặt 8", "19:30", 3, 42], ["S02", "Doraemon", "09:15", 1, 120],
            ["S03", "Lật Mặt 8", "09:15", 2, 42], ["S04", "Mai", "21:50", 1, 0],
            ["S05", "Doraemon", "14:00", 2, 80], ["S06", "Mai", "19:30", 1, 42]]


def check_criterion(text):
    """Tiêu chí "1" (giờ), "2" (ghế trống), "3" (phim); trả chuỗi đã bỏ khoảng trắng; sai thì ValueError."""
    cleaned = str(text).strip()
    if cleaned not in ("1", "2", "3"):
        raise ValueError("Tiêu chí phải là 1, 2 hoặc 3")
    return cleaned


def sort_shows(shows, criterion):
    """List MỚI các suất xếp theo tiêu chí (một lần sorted với khóa tuple, không dùng reverse; không sửa shows).

    "1": giờ tăng, cùng giờ thì phòng tăng.
    "2": ghế trống giảm, cùng ghế thì giờ tăng, rồi phòng tăng.
    "3": tên phim A-Z, cùng phim thì giờ tăng.
    """
    mode = check_criterion(criterion)
    if mode == "1":
        # Chỉ dùng sorted một lần với khóa tuple, không dùng reverse
        return sorted(shows, key=lambda s: (s[2], s[3]))
    if mode == "2":
        # Đổi dấu -s[4] để ghế trống giảm dần nhưng giữ giờ và phòng tăng dần
        return sorted(shows, key=lambda s: (-s[4], s[2], s[3]))
    return sorted(shows, key=lambda s: (s[1], s[2]))


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    target = str(code).strip().upper()
    for show in shows:
        if str(show[0]).strip().upper() == target:
            return show
    raise ValueError(f"Không có suất {target}")


def _parse_positive_int(text):
    """Chuyển chuỗi sang số nguyên dương, sai định dạng trả về None."""
    raw = str(text).strip()
    if not raw or not raw.isdigit():
        return None
    return int(raw)


def book(shows, code, seats_text):
    """Đặt vé: trừ số ghế trống của suất; trả (mã, ghế còn lại)."""
    target = str(code).strip().upper()
    show = find_show(shows, target)
    available = show[4]

    if available == 0:
        raise ValueError(f"Suất {show[0]} đã hết vé")

    qty = _parse_positive_int(seats_text)
    if qty is None or qty < 1 or qty > available:
        raise ValueError(f"Số vé phải từ 1 đến {available}")

    show[4] = available - qty
    return show[0], show[4]


def still_open(shows):
    """List MỚI các suất còn ghế trống, xếp như tiêu chí "1"."""
    open_shows = [show for show in shows if show[4] > 0]
    return sort_shows(open_shows, "1")