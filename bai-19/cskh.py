---

## **2. Mã nguồn `cskh.py`**

```python
"""Công cụ tra cứu bằng dòng lệnh cho bộ phận chăm sóc khách hàng của Shopee."""


def _normalize_code(code):
    """Chuẩn hóa mã đơn: bỏ khoảng trắng hai đầu và chuyển thành chữ hoa."""
    return code.strip().upper()


def _normalize_buyer(buyer):
    """Chuẩn hóa mã khách: bỏ khoảng trắng hai đầu và chuyển thành chữ thường."""
    return buyer.strip().lower()


def _normalize_status(status):
    """Chuẩn hóa trạng thái: chữ thường và gộp khoảng trắng liên tiếp thành một dấu cách."""
    return " ".join(status.strip().lower().split())


def find_order(orders, code):
    """Trả về (vị trí tính từ 1 của đơn có mã code, số đơn đã xét); không có thì (None, số đơn đã xét) (xem đề, mục 2.1).

    Ý tưởng: Tìm kiếm tuần tự qua orders và dừng ngay khi gặp mã khớp.
    Độ phức tạp thời gian: O(n). Bộ nhớ phụ: O(1).
    """
    target = _normalize_code(code)
    checked = 0
    for idx, order in enumerate(orders):
        checked += 1
        if _normalize_code(order["code"]) == target:
            return (idx + 1, checked)
    return (None, checked)


def count_status(orders, status):
    """Trả về số đơn có trạng thái status, không phân biệt hoa thường (xem đề, mục 2.1).

    Ý tưởng: Duyệt toàn bộ orders và đếm các đơn có trạng thái trùng sau chuẩn hóa.
    Độ phức tạp thời gian: O(n). Bộ nhớ phụ: O(1).
    """
    target = _normalize_status(status)
    total = 0
    for order in orders:
        if _normalize_status(order["status"]) == target:
            total += 1
    return total


def orders_of(orders, buyer):
    """Trả về list mã đơn của khách buyer, theo thứ tự trong orders (xem đề, mục 2.1).

    Ý tưởng: Duyệt tuần tự orders và lấy mã đơn của các đơn thuộc khách buyer.
    Độ phức tạp thời gian: O(n). Bộ nhớ phụ: O(n) trong trường hợp xấu nhất.
    """
    target = _normalize_buyer(buyer)
    matched = []
    for order in orders:
        if _normalize_buyer(order["buyer"]) == target:
            matched.append(order["code"])
    return matched


def duplicate_codes(orders):
    """Trả về list các mã đơn xuất hiện từ hai lần trở lên, xếp tăng dần, mỗi mã một lần (xem đề, mục 2.1).

    Ý tưởng: Tạo bản sao danh sách mã đã chuẩn hóa, sắp xếp tăng dần, rồi đếm số lần xuất hiện
    liên tiếp của từng mã để ghi nhận các mã có số lần >= 2 đúng một lần.
    Độ phức tạp thời gian: O(n log n). Bộ nhớ phụ: O(n).
    """
    if not orders:
        return []

    sorted_codes = sorted(_normalize_code(order["code"]) for order in orders)
    duplicates = []
    current_code = sorted_codes[0]
    run_count = 1

    for i in range(1, len(sorted_codes)):
        if sorted_codes[i] == current_code:
            run_count += 1
        else:
            if run_count >= 2:
                duplicates.append(current_code)
            current_code = sorted_codes[i]
            run_count = 1

    if run_count >= 2:
        duplicates.append(current_code)

    return duplicates


def handle(orders, line):
    """Xử lý một dòng lệnh, trả về thông báo (xem đề, mục 2.2 và 3)."""
    trimmed = line.strip()
    if not trimmed:
        return "Chưa nhập lệnh."

    parts = trimmed.split()
    command = parts[0].upper()
    rest_text = " ".join(parts[1:])

    if command == "TIM":
        if not rest_text:
            return "Thiếu thông tin. Cú pháp: TIM <mã đơn>"
        target_code = _normalize_code(rest_text)
        pos, checked = find_order(orders, target_code)
        if pos is None:
            return f"Không tìm thấy {target_code} (đã xét {checked} đơn)."
        order_status = orders[pos - 1]["status"]
        return f"Đơn {target_code}: {order_status} (vị trí {pos}, đã xét {checked} đơn)."

    if command == "DEM":
        if not rest_text:
            return "Thiếu thông tin. Cú pháp: DEM <trạng thái>"
        normalized_status = _normalize_status(rest_text)
        total = count_status(orders, normalized_status)
        return f'Có {total} đơn "{normalized_status}".'

    if command == "KHACH":
        if not rest_text:
            return "Thiếu thông tin. Cú pháp: KHACH <mã khách>"
        target_buyer = _normalize_buyer(rest_text)
        customer_orders = orders_of(orders, target_buyer)
        if not customer_orders:
            return f"Khách {target_buyer} chưa có đơn."
        joined_orders = ", ".join(customer_orders)
        return f"Khách {target_buyer} có {len(customer_orders)} đơn: {joined_orders}."

    if command == "TRUNG":
        dups = duplicate_codes(orders)
        if not dups:
            return "Không có mã đơn trùng."
        return f"Có {len(dups)} mã đơn trùng: {', '.join(dups)}."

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
    for line in [
        "TIM dh1004",
        "TIM DH9999",
        "  dem   đang giao ",
        "KHACH An.Nguyen",
        "KHACH dung.pham",
        "TRUNG",
        "TIM",
        "XOA DH1001",
        "",
    ]:
        print(">", line)
        print(handle(orders, line))
3. Mã nguồn nghien_cuu.py
Python
"""So sánh hiệu năng duplicate_codes (sắp xếp bản sao vs collections.Counter) với 200.000 đơn."""

from collections import Counter
import timeit
from cskh import _normalize_code, duplicate_codes as duplicate_codes_sorted


def duplicate_codes_counter(orders):
    """Tìm mã đơn trùng bằng Counter và sắp xếp tăng dần kết quả."""
    counts = Counter(_normalize_code(order["code"]) for order in orders)
    return sorted(code for code, cnt in counts.items() if cnt >= 2)


def make_orders(n=200_000):
    """Tạo danh sách n đơn có xen kẽ các mã trùng lặp."""
    data = []
    for i in range(n):
        code_num = i % 150_000
        data.append(
            {
                "code": f"dh{code_num:06d}" if i % 7 == 0 else f"DH{code_num:06d}",
                "buyer": f"khach_{i % 5000}",
                "status": "Đang giao",
            }
        )
    return data


if __name__ == "__main__":
    sample_orders = make_orders(200_000)

    assert duplicate_codes_sorted(sample_orders) == duplicate_codes_counter(sample_orders)

    t_sorted = min(
        timeit.repeat(lambda: duplicate_codes_sorted(sample_orders), repeat=5, number=3)
    ) / 3
    t_counter = min(
        timeit.repeat(lambda: duplicate_codes_counter(sample_orders), repeat=5, number=3)
    ) / 3

    print(f"Sắp xếp bản sao (200.000 đơn): {t_sorted:.4f} giây")
    print(f"Counter + sorted (200.000 đơn): {t_counter:.4f} giây")