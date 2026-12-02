"""Bảng xếp hạng sản phẩm bán chạy của gian hàng Shopee."""


def top_k_v1(sales, k):
    """Giải pháp 1: Sắp xếp toàn bộ danh sách theo (-sold, index) rồi lấy k phần tử đầu.

    Độ phức tạp thời gian: O(n log n) với n = len(sales).
    Độ phức tạp bộ nhớ phụ: O(n).
    """
    if k <= 0 or not sales:
        return []

    indexed_items = sorted(
        enumerate(sales),
        key=lambda pair: (-pair[1]["sold"], pair[0]),
    )
    limit = min(k, len(indexed_items))
    return [(item["code"], item["sold"]) for _, item in indexed_items[:limit]]


def top_k_v2(sales, k):
    """Giải pháp 2: Duy trì danh sách ứng viên tối đa k phần tử tốt nhất khi duyệt qua sales.

    Độ phức tạp thời gian: O(n * k * log k) trong trường hợp xấu nhất.
    Độ phức tạp bộ nhớ phụ: O(k).
    """
    if k <= 0 or not sales:
        return []

    top_candidates = []
    for idx, item in enumerate(sales):
        entry = (-item["sold"], idx, item["code"])
        if len(top_candidates) < k:
            top_candidates.append(entry)
            top_candidates.sort()
        elif entry < top_candidates[-1]:
            top_candidates[-1] = entry
            top_candidates.sort()

    return [(code, -neg_sold) for neg_sold, _, code in top_candidates]


def top_message(sales, k):
    """Trả về thông báo bảng xếp hạng, dùng giải pháp top_k_v2.

    Độ phức tạp thời gian: O(n * k * log k) với k thực tế = min(k, len(sales)).
    Độ phức tạp bộ nhớ phụ: O(k).
    """
    if k <= 0:
        return "Số sản phẩm cần xếp hạng phải lớn hơn 0."
    if not sales:
        return "Gian hàng chưa bán được sản phẩm nào."

    ranked = top_k_v2(sales, k)
    items_text = ", ".join(f"{code} ({sold})" for code, sold in ranked)
    return f"Top {len(ranked)} bán chạy: {items_text}"


if __name__ == "__main__":
    sales = [
        {"code": "SP01", "sold": 95},
        {"code": "SP02", "sold": 40},
        {"code": "SP03", "sold": 120},
        {"code": "SP04", "sold": 7},
        {"code": "SP05", "sold": 95},
        {"code": "SP06", "sold": 60},
    ]
    print("Top 3 (cách 1):", top_k_v1(sales, 3))
    print("Top 3 (cách 2):", top_k_v2(sales, 3))
    print(top_message(sales, 3))
    print(top_message(sales, 10))
    print(top_message(sales, 0))
    print(top_message([], 3))
    print("Thứ tự gốc giữ nguyên:", [s["code"] for s in sales])