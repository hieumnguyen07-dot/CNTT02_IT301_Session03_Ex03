"""Nghiệp vụ check-in, tra cứu và thống kê hành lý cho chuyến bay VJ123."""

import copy
import re

_CODE_PATTERN = re.compile(r"^[A-Za-z]{2}[0-9]{3}$")

_SAMPLE_PASSENGERS = [
    ["AB123", "Nguyễn Minh An", 15],
    ["BK207", "Trần Thu Bình", 23],
    ["CK310", "Lê Hoàng Cường", 7],
    ["DN452", "Phạm Ngọc Dung", 20],
    ["HV518", "Đỗ Quốc Huy", 25],
    ["QT609", "Vũ Thị Quỳnh", 12],
]


def make_passengers():
    """Trả về bản sao danh sách 6 hành khách mẫu."""
    return copy.deepcopy(_SAMPLE_PASSENGERS)


def is_valid_code(code):
    """Kiểm tra mã đặt chỗ hợp lệ: gồm đúng 2 chữ cái và 3 chữ số."""
    if not isinstance(code, str):
        return False
    return bool(_CODE_PATTERN.match(code.strip()))


def normalize_code(code):
    """Chuẩn hóa mã đặt chỗ về chữ hoa."""
    return code.strip().upper()


def check_in(passengers, code, full_name, baggage_kg):
    """
    Chèn hành khách mới vào đúng vị trí để danh sách luôn tăng dần theo mã đặt chỗ.

    Trả về tuple (ok, message, position).
    """
    if not is_valid_code(code):
        return False, "Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số", None

    normalized_code = normalize_code(code)

    if not isinstance(full_name, str) or full_name.strip() == "":
        return False, "Lỗi: Họ tên không được để trống", None

    if isinstance(baggage_kg, bool) or not isinstance(baggage_kg, int):
        return False, "Lỗi: Hành lý ký gửi phải là số nguyên từ 0 đến 40", None

    if baggage_kg < 0 or baggage_kg > 40:
        return False, "Lỗi: Hành lý ký gửi phải là số nguyên từ 0 đến 40", None

    insert_index = len(passengers)
    for idx, item in enumerate(passengers):
        existing_code = item[0]
        if existing_code == normalized_code:
            return False, f"Lỗi: Mã đặt chỗ {normalized_code} đã check-in", None
        if existing_code > normalized_code:
            insert_index = idx
            break

    clean_name = full_name.strip()
    passengers.insert(insert_index, [normalized_code, clean_name, baggage_kg])
    position = insert_index + 1
    total = len(passengers)
    return True, f"Đã check-in {normalized_code} ở vị trí {position}/{total}.", position


def search_sequential(passengers, code):
    """Tìm tuần tự theo mã đặt chỗ; trả về (hành_khách_hoặc_None, số_lần_so_sánh)."""
    if not is_valid_code(code):
        return None, 0

    target = normalize_code(code)
    comparisons = 0
    for item in passengers:
        comparisons += 1
        if item[0] == target:
            return item, comparisons
    return None, comparisons


def search_early_stop(passengers, code):
    """Tìm có dừng sớm trên danh sách tăng dần; trả về (hành_khách_hoặc_None, số_lần_so_sánh)."""
    if not is_valid_code(code):
        return None, 0

    target = normalize_code(code)
    comparisons = 0
    for item in passengers:
        comparisons += 1
        if item[0] == target:
            return item, comparisons
        if item[0] > target:
            break
    return None, comparisons


def summarize_baggage(passengers):
    """Tính tổng kg hành lý và số khách vượt 20 kg với bộ nhớ phụ O(1)."""
    total_kg = 0
    over_20_count = 0
    for item in passengers:
        kg = item[2]
        total_kg += kg
        if kg > 20:
            over_20_count += 1
    return total_kg, over_20_count
