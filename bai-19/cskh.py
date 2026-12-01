"""Công cụ tra cứu bằng dòng lệnh cho bộ phận chăm sóc khách hàng của Shopee."""


def find_order(orders, code):
    """Trả về (vị trí tính từ 1 của đơn có mã code, số đơn đã xét); không có thì (None, số đơn đã xét) (xem đề, mục 2.1)."""
    checked = 0
    for position, order in enumerate(orders, start=1):
        checked += 1
        if order["code"] == code:
            return position, checked
    return None, checked


def count_status(orders, status):
    """Trả về số đơn có trạng thái status, không phân biệt hoa thường (xem đề, mục 2.1)."""
    normalized_status = status.casefold()
    count = 0
    for order in orders:
        if order["status"].casefold() == normalized_status:
            count += 1
    return count


def orders_of(orders, buyer):
    """Trả về list mã đơn của khách buyer, theo thứ tự trong orders (xem đề, mục 2.1)."""
    normalized_buyer = buyer.casefold()
    return [
        order["code"]
        for order in orders
        if order["buyer"].casefold() == normalized_buyer
    ]


def duplicate_codes(orders):
    """Trả về list các mã đơn xuất hiện từ hai lần trở lên, xếp tăng dần, mỗi mã một lần (xem đề, mục 2.1)."""
    codes = sorted(order["code"] for order in orders)
    duplicates = []
    previous_code = None
    run_length = 0

    for code in codes:
        if code != previous_code:
            previous_code = code
            run_length = 1
        else:
            if run_length == 1:
                duplicates.append(code)
            run_length += 1

    return duplicates


def handle(orders, line):
    """Xử lý một dòng lệnh, trả về thông báo (xem đề, mục 2.2 và 3)."""
    parts = line.split()
    if not parts:
        return "Chưa nhập lệnh."

    command = parts[0].upper()
    if command == "TIM":
        if len(parts) < 2:
            return "Thiếu thông tin. Cú pháp: TIM <mã đơn>"
        code = parts[1].upper()
        position, checked = find_order(orders, code)
        if position is None:
            return f"Không tìm thấy {code} (đã xét {checked} đơn)."
        status = orders[position - 1]["status"]
        return f"Đơn {code}: {status} (vị trí {position}, đã xét {checked} đơn)."

    if command == "DEM":
        if len(parts) < 2:
            return "Thiếu thông tin. Cú pháp: DEM <trạng thái>"
        status = " ".join(parts[1:])
        count = count_status(orders, status)
        return f'Có {count} đơn "{status}".'

    if command == "KHACH":
        if len(parts) < 2:
            return "Thiếu thông tin. Cú pháp: KHACH <mã khách>"
        buyer = parts[1].casefold()
        codes = orders_of(orders, buyer)
        if not codes:
            return f"Khách {buyer} chưa có đơn."
        return f"Khách {buyer} có {len(codes)} đơn: {', '.join(codes)}."

    if command == "TRUNG":
        codes = duplicate_codes(orders)
        if not codes:
            return "Không có mã đơn trùng."
        return f"Có {len(codes)} mã đơn trùng: {', '.join(codes)}."

    return f"Lệnh không hợp lệ: {command}"


if __name__ == "__main__":
    orders = [
        {"code": "DH1001", "buyer": "an.nguyen", "status": "Đang giao"},
        {"code": "DH1002", "buyer": "binh.tran", "status": "Đã giao"},
        {"code": "DH1003", "buyer": "an.nguyen", "status": "Chờ lấy hàng"},
        {"code": "DH1004", "buyer": "chi.le", "status": "Đang giao"},
        {"code": "DH1002", "buyer": "binh.tran", "status": "Đã giao"},
        {"code": "DH1005", "buyer": "an.nguyen", "status": "Đã hủy"},
    ]
    for line in ["TIM dh1004", "TIM DH9999", "  dem   đang giao ", "KHACH An.Nguyen", "KHACH dung.pham",
                 "TRUNG", "TIM", "XOA DH1001", ""]:
        print(">", line)
        print(handle(orders, line))
