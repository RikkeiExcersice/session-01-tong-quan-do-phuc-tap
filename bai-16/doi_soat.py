---

## **2. Mã nguồn `doi_soat.py`**

```python
"""Đối soát danh sách đơn giữa hệ thống Shopee và đơn vị vận chuyển."""


def normalize_code(code):
    """Có sẵn: chuẩn hóa mã đơn (bỏ khoảng trắng hai đầu, chữ hoa)."""
    return code.strip().upper()


def same_orders_v1(ours, carrier):
    """Giải pháp 1: Chuẩn hóa và sắp xếp hai danh sách bản sao rồi so sánh trực tiếp.

    Không sửa ours hay carrier; không dùng set, dict hay collections.
    Độ phức tạp thời gian: O(n log n) với n = len(ours) (khi len(ours) == len(carrier)).
    Độ phức tạp bộ nhớ phụ: O(n).
    """
    if len(ours) != len(carrier):
        return False
    if not ours:
        return True

    normalized_ours = sorted(normalize_code(code) for code in ours)
    normalized_carrier = sorted(normalize_code(code) for code in carrier)
    return normalized_ours == normalized_carrier


def same_orders_v2(ours, carrier):
    """Giải pháp 2: Duyệt từng mã chuẩn hóa của ours và khớp/xóa một mã tương ứng trong bản sao carrier.

    Không sửa ours hay carrier; không dùng set, dict hay collections.
    Độ phức tạp thời gian: O(n^2) trong trường hợp xấu nhất với n = len(ours).
    Độ phức tạp bộ nhớ phụ: O(n).
    """
    if len(ours) != len(carrier):
        return False
    if not ours:
        return True

    remaining_carrier = [normalize_code(code) for code in carrier]
    for code in ours:
        target = normalize_code(code)
        matched_index = -1
        for idx, candidate in enumerate(remaining_carrier):
            if candidate == target:
                matched_index = idx
                break
        if matched_index == -1:
            return False
        remaining_carrier.pop(matched_index)

    return True


def reconcile_message(ours, carrier):
    """Trả về thông báo đối soát, dùng giải pháp same_orders_v1 (O(n log n)).

    Độ phức tạp thời gian: O(n log n) với n = len(ours).
    Độ phức tạp bộ nhớ phụ: O(n).
    """
    if not ours and not carrier:
        return "Chưa có đơn để đối soát."
    if len(ours) != len(carrier):
        return f"Lệch: số đơn khác nhau ({len(ours)} và {len(carrier)})."

    if same_orders_v1(ours, carrier):
        return f"Khớp {len(ours)} đơn."
    return "Lệch: có mã đơn không khớp."


if __name__ == "__main__":
    ours = ["DH9001", "DH9002", "DH9003", "DH9004", "DH9005"]
    carrier = ["DH9003", " dh9001", "DH9005", "DH9002", "DH9004 "]
    print("Ngày 11/11:", same_orders_v1(ours, carrier), same_orders_v2(ours, carrier), "|", reconcile_message(ours, carrier))
    print("Thiếu một đơn:", reconcile_message(ours, carrier[:4]))
    twice = ["DH9001", "DH9001", "DH9002"]
    print("Trùng số lần khác nhau:", same_orders_v1(twice, ["DH9001", "DH9002", "DH9002"]), same_orders_v2(twice, ["DH9001", "DH9002", "DH9002"]))
    print("Sai một mã:", reconcile_message(ours, ["DH9003", "DH9001", "DH9005", "DH9002", "DH9006"]))
    print("Hai bên chưa có đơn:", reconcile_message([], []))
    print("List của đơn vị vận chuyển giữ nguyên:", carrier)