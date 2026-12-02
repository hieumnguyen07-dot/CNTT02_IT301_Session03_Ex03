
from check_in import (
    check_in,
    is_valid_code,
    make_passengers,
    normalize_code,
    search_early_stop,
    search_sequential,
    summarize_baggage,
)

MAIN_MENU = (
    "===== VIETJET VJ123 - QUẦY CHECK-IN =====\n"
    "1. Xem danh sách hành khách\n"
    "2. Check-in hành khách\n"
    "3. Tra cứu mã đặt chỗ\n"
    "4. Thống kê hành lý\n"
    "5. Thoát"
)

VIEW_MENU = "1. Toàn bộ  2. k người đầu  3. k người cuối"
SEARCH_MENU = "1. Tìm tuần tự  2. Tìm có dừng sớm"


def _print_passengers(rows):
    for idx, passenger in enumerate(rows, start=1):
        code, name, kg = passenger
        print(f"{idx}. {code} | {name} | {kg} kg")


def _parse_positive_int(raw_value):
    text = raw_value.strip()
    if not text.isdigit():
        return None
    value = int(text)
    if value <= 0:
        return None
    return value


def _handle_view(passengers):
    print(VIEW_MENU)
    sub_choice = input("Chọn cách xem: ").strip()
    if sub_choice not in ("1", "2", "3"):
        print("Lựa chọn không hợp lệ.")
        return

    if sub_choice == "1":
        _print_passengers(passengers)
        print(f"Tổng: {len(passengers)} hành khách")
        return

    raw_k = input("Số hành khách: ")
    k = _parse_positive_int(raw_k)
    if k is None:
        print("Lỗi: Số hành khách phải là số nguyên dương")
        return

    if sub_choice == "2":
        _print_passengers(passengers[:k])
    else:
        start_idx = max(0, len(passengers) - k)
        _print_passengers(passengers[start_idx:])


def _handle_check_in(passengers):
    code = input("Mã đặt chỗ: ")
    full_name = input("Họ tên: ")
    raw_kg = input("Hành lý ký gửi (kg): ").strip()

    # Chuyển chuỗi số nguyên an toàn; nếu sai định dạng thì truyền chuỗi để báo lỗi chuẩn
    baggage_input = int(raw_kg) if raw_kg.lstrip("-").isdigit() else raw_kg
    _, message, _ = check_in(passengers, code, full_name, baggage_input)
    print(message)


def _handle_search(passengers):
    print(SEARCH_MENU)
    sub_choice = input("Chọn cách tìm: ").strip()
    if sub_choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    code = input("Mã đặt chỗ: ")
    if not is_valid_code(code):
        print("Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")
        return

    normalized = normalize_code(code)
    if sub_choice == "1":
        label = "Tìm tuần tự"
        found, comparisons = search_sequential(passengers, normalized)
    else:
        label = "Tìm có dừng sớm"
        found, comparisons = search_early_stop(passengers, normalized)

    if found is not None:
        p_code, p_name, p_kg = found
        print(f"{label}: {p_code} | {p_name} | {p_kg} kg (so sánh {comparisons} mã).")
    else:
        print(f"{label}: không có {normalized} (so sánh {comparisons} mã).")


def _handle_summary(passengers):
    total_kg, over_20 = summarize_baggage(passengers)
    print(f"Tổng hành lý: {total_kg} kg | Số hành khách vượt 20 kg: {over_20}")


def run():
    passengers = make_passengers()
    while True:
        print(MAIN_MENU)
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            _handle_view(passengers)
        elif choice == "2":
            _handle_check_in(passengers)
        elif choice == "3":
            _handle_search(passengers)
        elif choice == "4":
            _handle_summary(passengers)
        elif choice == "5":
            print("Đóng quầy check-in. Chúc chuyến bay tốt đẹp!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    run()
