"""Báo cáo khách hàng thân thiết của gian hàng Shopee. Hàm loyal_customers do trợ lý AI viết."""


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã.

    Đã sửa từ mã AI (giữ cách đếm bằng count()):
    - Chuẩn hóa mã khách: bỏ khoảng trắng thừa và chuyển thành chữ hoa.
    - Sửa điều kiện ngưỡng thành >= min_orders.
    - Sắp xếp kết quả tăng dần theo mã.
    - Không làm thay đổi list buyers đầu vào.

    Độ phức tạp thời gian: O(n^2) với n = len(buyers).
    Độ phức tạp bộ nhớ phụ: O(n).
    """
    if not buyers:
        return []

    normalized = [b.strip().upper() for b in buyers]
    result = []
    for code in normalized:
        if normalized.count(code) >= min_orders and code not in result:
            result.append(code)

    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp thứ hai: chuẩn hóa, sắp xếp danh sách bản sao rồi đếm các đoạn mã giống nhau liên tiếp.

    Không dùng set, dict hay collections; không làm thay đổi list buyers đầu vào.
    Độ phức tạp thời gian: O(n log n) với n = len(buyers).
    Độ phức tạp bộ nhớ phụ: O(n).
    """
    if not buyers:
        return []

    normalized = [b.strip().upper() for b in buyers]
    normalized.sort()

    result = []
    current_code = normalized[0]
    count = 1

    for i in range(1, len(normalized)):
        if normalized[i] == current_code:
            count += 1
        else:
            if count >= min_orders:
                result.append(current_code)
            current_code = normalized[i]
            count = 1

    if count >= min_orders:
        result.append(current_code)

    return result


if __name__ == "__main__":
    test_cases = [
        (["KH01", "KH02", "KH01", "KH03", "KH01"], 2),
        (["KH01", "KH02", "KH01"], 2),
        (["kh01", " KH01 ", "Kh01"], 2),
        (["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2),
        (["KH09", "KH02", "KH09", "KH02"], 2),
        (["KH05", "KH01", "KH05", "KH01", "KH03", "KH03"], 2),
        ([], 1),
    ]

    for idx, (sample_buyers, threshold) in enumerate(test_cases, start=1):
        original_snapshot = list(sample_buyers)
        res_v1 = loyal_customers(sample_buyers, threshold)
        res_v2 = loyal_customers_fast(sample_buyers, threshold)
        assert sample_buyers == original_snapshot, "List đầu vào bị thay đổi!"
        assert res_v1 == res_v2, f"Lệch kết quả ở test {idx}: {res_v1} != {res_v2}"
        print(f"Test {idx} (ngưỡng {threshold}): {res_v2}")