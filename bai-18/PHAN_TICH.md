# PHÂN TÍCH, THIẾT KẾ VÀ NGHIÊN CỨU MỞ RỘNG — `ton_kho.py`

## 1. Phân tích Input / Output và các trường hợp bẫy

### `is_valid(product)`
- **Input:** `product` (`dict`), kỳ vọng có khóa `"price"` (và `"code"`, `"stock"`).
- **Output:** `bool` — `True` nếu `price` là số nguyên (`int`, không phải `bool`) và `price > 0`; ngược lại `False`.
- **Bẫy 1 (Dòng lỗi):** `price = 0`, `price = -5`, `price = 99.5` (hoặc kiểu không phải số nguyên dương) đều trả về `False`.

### `inventory_summary(products)`
- **Input:** `products` (`list[dict]`).
- **Output:** `dict` gồm 6 khóa: `valid`, `out_of_stock`, `stock_value`, `cheapest`, `priciest`, `skipped`.
- **Xử lý các bẫy:**
  - **Bẫy 1 (Dòng lỗi):** Dòng không hợp lệ tăng `skipped += 1` và bỏ qua, không tính vào các chỉ số còn lại.
  - **Bẫy 2 (Tồn kho âm):** Sản phẩm hợp lệ có `stock <= 0` tăng `out_of_stock += 1`, và chỉ cộng `price * stock` vào `stock_value` khi `stock > 0` (tồn kho $\le 0$ không làm giảm `stock_value`).
  - **Bẫy 3 (Bằng giá):** Chỉ cập nhật `cheapest` khi `price < min_price` (nghiêm ngặt `<`), và chỉ cập nhật `priciest` khi `price > max_price` (nghiêm ngặt `>`), nên sản phẩm đứng trước được giữ lại khi bằng giá.
  - **Bẫy 5 (Không có sản phẩm hợp lệ):** `valid = 0`, `out_of_stock = 0`, `stock_value = 0`, `cheapest = None`, `priciest = None`, `skipped` bằng số dòng lỗi.

### `restock_list(products, k)`
- **Input:** `products` (`list[dict]`), `k` (`int`).
- **Output:** `list[str]` chứa mã của tối đa `k` sản phẩm hợp lệ có `stock` thấp nhất, sắp xếp theo `(stock, index_ban_dau)`.
- **Xử lý các bẫy:**
  - **Bẫy 1 & 2:** Chỉ xét sản phẩm hợp lệ; tồn kho âm (`-2`) là thấp nhất nên đứng đầu danh sách cần nhập thêm.
  - **Bẫy 3 (Bằng tồn kho):** Dùng chỉ số `index` làm khóa phụ tăng dần nên sản phẩm xuất hiện trước xếp trên.
  - **Bẫy 4 (`k` ngoài khoảng):** Nếu `k <= 0` trả về `[]`; nếu `k` lớn hơn số sản phẩm hợp lệ thì trả về toàn bộ danh sách sản phẩm hợp lệ đã sắp xếp.

### `summary_message(products)`
- **Input:** `products` (`list[dict]`).
- **Output:** `str` thông báo cuối ngày.
- **Bẫy 5 (Không có sản phẩm hợp lệ):** Trả về `f"Chưa có sản phẩm hợp lệ. Bỏ qua {summary['skipped']} dòng lỗi."`.
- **Trường hợp có sản phẩm hợp lệ:** Trả về `f"{summary['valid']} sản phẩm, {summary['out_of_stock']} hết hàng. Giá trị tồn kho: {format_money(summary['stock_value'])}. Rẻ nhất: {summary['cheapest']}, đắt nhất: {summary['priciest']}. Bỏ qua {summary['skipped']} dòng lỗi."`.

---

## 2. Biến trạng thái trong `inventory_summary` và Bảng chạy tay

### Các biến giữ trong một lượt duyệt (bộ nhớ phụ $O(1)$, không list, không `min`/`max`/`sort`/`sorted`)
- `valid`: số sản phẩm hợp lệ (`int`, khởi tạo `0`).
- `out_of_stock`: số sản phẩm hợp lệ có `stock <= 0` (`int`, khởi tạo `0`).
- `stock_value`: tổng `price * stock` cho các sản phẩm hợp lệ có `stock > 0` (`int`, khởi tạo `0`).
- `cheapest`: mã sản phẩm rẻ nhất (`str | None`, khởi tạo `None`).
- `min_price`: giá thấp nhất hiện tại (`int | None`, khởi tạo `None`).
- `priciest`: mã sản phẩm đắt nhất (`str | None`, khởi tạo `None`).
- `max_price`: giá cao nhất hiện tại (`int | None`, khởi tạo `None`).
- `skipped`: số dòng không hợp lệ (`int`, khởi tạo `0`).

### Bảng chạy tay trên 6 sản phẩm kịch bản (`shop`)

| Bước | Sản phẩm | Hợp lệ? | `valid` | `out_of_stock` | `stock_value` | `cheapest` (`min_price`) | `priciest` (`max_price`) | `skipped` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Khởi tạo | — | — | `0` | `0` | `0` | `None` (`None`) | `None` (`None`) | `0` |
| 1 | `SP01` (`259000`, `stock=12`) | Có | `1` | `0` | `3108000` | `SP01` (`259000`) | `SP01` (`259000`) | `0` |
| 2 | `SP02` (`1490000`, `stock=3`) | Có | `2` | `0` | `7578000` | `SP01` (`259000`) | `SP02` (`1490000`) | `0` |
| 3 | `SP03` (`99000`, `stock=0`) | Có | `3` | `1` | `7578000` | `SP03` (`99000`) | `SP02` (`1490000`) | `0` |
| 4 | `SP04` (`99000`, `stock=-2`) | Có | `4` | `2` | `7578000` | `SP03` (`99000`) | `SP02` (`1490000`) | `0` |
| 5 | `SP05` (`0`, `stock=40`) | Không | `4` | `2` | `7578000` | `SP03` (`99000`) | `SP02` (`1490000`) | `1` |
| 6 | `SP06` (`459000`, `stock=5`) | Có | `5` | `2` | `9873000` | `SP03` (`99000`) | `SP02` (`1490000`) | `1` |

---

## 3. Vì sao `restock_list` được tạo bản sao còn `inventory_summary` thì không, và Mã giả `restock_list`

- **`inventory_summary`** chỉ cần tổng hợp vài giá trị tích lũy/cực trị (số lượng, tổng tiền, mã rẻ nhất/đắt nhất), hoàn toàn có thể cập nhật từng phần tử một khi duyệt qua `products` với bộ nhớ phụ $O(1)$.
- **`restock_list`** phải sắp xếp nhiều phần tử theo `stock` (và giữ ổn định theo thứ tự xuất hiện ban đầu khi bằng `stock`). Nếu gọi `.sort()` trực tiếp trên `products` sẽ làm hỏng thứ tự đăng bán gốc của danh sách mà các màn hình/tác vụ khác đang dùng, nên cần tạo danh sách ứng viên mới (bản sao các bản ghi hợp lệ kèm chỉ số gốc) để sắp xếp an toàn.

### Mã giả `restock_list(products, k)`
```text
HÀM restock_list(products, k):
    NẾU k <= 0:
        TRẢ VỀ []
    candidates = []
    VỚI idx, item TRONG enumerate(products):
        NẾU is_valid(item):
            thêm (item["stock"], idx, item["code"]) VÀO candidates
    NẾU candidates RỖNG:
        TRẢ VỀ []
    SẮP_XẾP candidates tăng dần theo (stock, idx)
    limit = min(k, len(candidates))
    TRẢ VỀ [code VỚI (stock, idx, code) TRONG candidates[:limit]]