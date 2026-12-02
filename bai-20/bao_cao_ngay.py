"""Báo cáo cuối ngày của sàn Shopee. Hàm daily_report là bản đang chạy; bạn viết daily_report_fast."""


def daily_report(orders):
    """Có sẵn: bản đang chạy. orders là list dict {"code", "buyer", "amount"}. Không sửa hàm này."""
    total = 0
    for o in orders:
        total += o["amount"]

    buyers = []
    for o in orders:
        if o["buyer"] not in buyers:
            buyers.append(o["buyer"])

    best_buyer, best_spent = None, -1
    for b in buyers:
        spent = 0
        for o in orders:
            if o["buyer"] == b:
                spent += o["amount"]
        if spent > best_spent:
            best_buyer, best_spent = b, spent

    big = []
    for o in orders:
        average = sum(x["amount"] for x in orders) / len(orders)
        if o["amount"] > 2 * average:
            big.append(o["code"])

    orders.sort(key=lambda o: o["amount"], reverse=True)
    return {"total": total, "buyers": len(buyers), "best_buyer": best_buyer,
            "big_orders": big, "largest": orders[0]["code"]}


def _summarize_buyers_without_hash(orders):
    """Gom đơn theo khách bằng sắp xếp bản sao (không dùng set/dict/collections).

    Trả về (so_khach_khac_nhau, khach_chi_nhieu_nhat).
    Độ phức tạp thời gian: O(n log n). Bộ nhớ phụ: O(n).
    """
    entries = sorted(
        (o["buyer"], idx, o["amount"])
        for idx, o in enumerate(orders)
    )

    distinct_buyers = 0
    best_buyer = None
    best_spent = -1
    best_first_idx = len(orders) + 1

    current_buyer = entries[0][0]
    current_spent = entries[0][2]
    current_first_idx = entries[0][1]

    for i in range(1, len(entries)):
        buyer, idx, amount = entries[i]
        if buyer == current_buyer:
            current_spent += amount
            if idx < current_first_idx:
                current_first_idx = idx
        else:
            distinct_buyers += 1
            if current_spent > best_spent or (
                current_spent == best_spent and current_first_idx < best_first_idx
            ):
                best_buyer = current_buyer
                best_spent = current_spent
                best_first_idx = current_first_idx

            current_buyer = buyer
            current_spent = amount
            current_first_idx = idx

    distinct_buyers += 1
    if current_spent > best_spent or (
        current_spent == best_spent and current_first_idx < best_first_idx
    ):
        best_buyer = current_buyer

    return distinct_buyers, best_buyer


def daily_report_fast(orders):
    """Bản bạn viết: cùng kết quả với daily_report, chạy 200.000 đơn trong 3 giây, không sửa orders (xem đề, mục 2).

    Ý tưởng: Tính total và largest trong một lượt O(n); gom đơn theo khách bằng sắp xếp bản sao O(n log n)
    không dùng set/dict/collections; tính average một lần rồi lọc big_orders theo thứ tự gốc O(n).
    Độ phức tạp thời gian: O(n log n). Bộ nhớ phụ: O(n).
    """
    if not orders:
        return {
            "total": 0,
            "buyers": 0,
            "best_buyer": None,
            "big_orders": [],
            "largest": None,
        }

    total = 0
    max_amount = None
    largest = None

    for o in orders:
        amount = o["amount"]
        total += amount
        if max_amount is None or amount > max_amount:
            max_amount = amount
            largest = o["code"]

    buyer_count, best_buyer = _summarize_buyers_without_hash(orders)

    average = total / len(orders)
    threshold = 2 * average
    big = [o["code"] for o in orders if o["amount"] > threshold]

    return {
        "total": total,
        "buyers": buyer_count,
        "best_buyer": best_buyer,
        "big_orders": big,
        "largest": largest,
    }


if __name__ == "__main__":
    def sample():
        return [
            {"code": "DH01", "buyer": "an", "amount": 300000},
            {"code": "DH02", "buyer": "binh", "amount": 1500000},
            {"code": "DH03", "buyer": "an", "amount": 200000},
            {"code": "DH04", "buyer": "chi", "amount": 250000},
            {"code": "DH05", "buyer": "binh", "amount": 100000},
            {"code": "DH06", "buyer": "dung", "amount": 1600000},
            {"code": "DH07", "buyer": "an", "amount": 150000},
        ]
    orders = sample()
    print("Bản đang chạy:", daily_report(orders))
    print("Thứ tự đơn sau khi chạy:", [o["code"] for o in orders])
    orders = sample()
    print("Bản của bạn:  ", daily_report_fast(orders))
    print("Thứ tự đơn sau khi chạy:", [o["code"] for o in orders])
    print("Ngày chưa có đơn:", daily_report_fast([]))