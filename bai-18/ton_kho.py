---

## **2. Mã nguồn `ton_kho.py`**

```python
"""Báo cáo tồn kho cuối ngày của gian hàng Shopee."""


def format_money(amount):
    """Có sẵn: viết số tiền theo kiểu Việt Nam, ví dụ 12340000 thành "12.340.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def is_valid(product):
    """Trả về True nếu sản phẩm hợp lệ: giá là số nguyên lớn hơn 0 (xem đề, mục 2.1)."""
    if not isinstance(product, dict):
        return False
    price = product.get("price")
    return isinstance(price, int) and not isinstance(price, bool) and price > 0


def inventory_summary(products):
    """Trả về dict tóm tắt tồn kho, duyệt list một lượt, bộ nhớ phụ O(1) (xem đề, mục 2.2)."""
    valid = 0
    out_of_stock = 0
    stock_value = 0
    cheapest = None
    min_price = None
    priciest = None
    max_price = None
    skipped = 0

    for product in products:
        if not is_valid(product):
            skipped += 1
            continue

        valid += 1
        code = product["code"]
        price = product["price"]
        stock = product["stock"]

        if stock <= 0:
            out_of_stock += 1
        else:
            stock_value += price * stock

        if min_price is None or price < min_price:
            min_price = price
            cheapest = code

        if max_price is None or price > max_price:
            max_price = price
            priciest = code

    return {
        "valid": valid,
        "out_of_stock": out_of_stock,
        "stock_value": stock_value,
        "cheapest": cheapest,
        "priciest": priciest,
        "skipped": skipped,
    }


def restock_list(products, k):
    """Trả về list mã k sản phẩm hợp lệ có tồn kho thấp nhất (xem đề, mục 2.3)."""
    if k <= 0:
        return []

    candidates = []
    for idx, product in enumerate(products):
        if is_valid(product):
            candidates.append((product["stock"], idx, product["code"]))

    if not candidates:
        return []

    candidates.sort(key=lambda item: (item[0], item[1]))
    limit = min(k, len(candidates))
    return [code for _, _, code in candidates[:limit]]


def summary_message(products):
    """Trả về thông báo cuối ngày cho người bán (xem đề, mục 2.4)."""
    summary = inventory_summary(products)
    if summary["valid"] == 0:
        return f"Chưa có sản phẩm hợp lệ. Bỏ qua {summary['skipped']} dòng lỗi."

    return (
        f"{summary['valid']} sản phẩm, {summary['out_of_stock']} hết hàng. "
        f"Giá trị tồn kho: {format_money(summary['stock_value'])}. "
        f"Rẻ nhất: {summary['cheapest']}, đắt nhất: {summary['priciest']}. "
        f"Bỏ qua {summary['skipped']} dòng lỗi."
    )


if __name__ == "__main__":
    shop = [
        {"code": "SP01", "price": 259000, "stock": 12},
        {"code": "SP02", "price": 1490000, "stock": 3},
        {"code": "SP03", "price": 99000, "stock": 0},
        {"code": "SP04", "price": 99000, "stock": -2},
        {"code": "SP05", "price": 0, "stock": 40},
        {"code": "SP06", "price": 459000, "stock": 5},
    ]
    print(inventory_summary(shop))
    print(summary_message(shop))
    print("Cần nhập thêm (3 sản phẩm):", restock_list(shop, 3))
    print("Cần nhập thêm (10 sản phẩm):", restock_list(shop, 10))
    print("Thứ tự gốc giữ nguyên:", [p["code"] for p in shop])
    print(summary_message([{"code": "SP09", "price": -5, "stock": 1}]))
    print(summary_message([]))
3. Mã nguồn nghien_cuu.py
Python
"""Đo bộ nhớ đỉnh với tracemalloc trên 200.000 sản phẩm."""

import tracemalloc
from ton_kho import inventory_summary, is_valid


def build_sample_products(n=200_000):
    """Tạo danh sách n sản phẩm mẫu để đo bộ nhớ."""
    items = []
    for i in range(n):
        if i % 50 == 0:
            price = 0
        else:
            price = 50_000 + (i % 100) * 1_000
        stock = (i % 20) - 2
        items.append({"code": f"SP{i:06d}", "price": price, "stock": stock})
    return items


def summary_with_intermediate_list(products):
    """Cách viết dùng list trung gian để tính min, max, sum giá hợp lệ."""
    valid_prices = [p["price"] for p in products if is_valid(p)]
    if not valid_prices:
        return None
    return min(valid_prices), max(valid_prices), sum(valid_prices)


def summary_with_generator(products):
    """Cách viết dùng generator expression để tính tổng giá hợp lệ."""
    return sum(p["price"] for p in products if is_valid(p))


def measure_peak_bytes(func, arg):
    """Đo bộ nhớ đỉnh (peak bytes) phát sinh trong quá trình chạy func(arg)."""
    tracemalloc.start()
    tracemalloc.reset_peak()
    func(arg)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak


if __name__ == "__main__":
    products = build_sample_products(200_000)

    peak_summary = measure_peak_bytes(inventory_summary, products)
    peak_list = measure_peak_bytes(summary_with_intermediate_list, products)
    peak_gen = measure_peak_bytes(summary_with_generator, products)

    print(f"inventory_summary (1 lượt, O(1) phụ) peak: {peak_summary:,} bytes")
    print(f"list trung gian (O(n) phụ) peak:           {peak_list:,} bytes")
    print(f"generator expression peak:                {peak_gen:,} bytes")