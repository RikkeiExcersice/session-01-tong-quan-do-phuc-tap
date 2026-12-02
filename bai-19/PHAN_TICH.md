# PHÂN TÍCH, THIẾT KẾ VÀ NGHIÊN CỨU MỞ RỘNG — `cskh.py`

## 1. Phân tích Input / Output và các trường hợp bẫy

### `find_order(orders, code)`
- **Input:** `orders` (`list[dict]`), `code` (`str`).
- **Output:** Tuple `(position, checked)` với `position` là số thứ tự bắt đầu từ `1` (hoặc `None` nếu không tìm thấy), và `checked` (`int`) là số phần tử đã duyệt qua.
- **Bẫy 1 & 3:** Chuẩn hóa `code` (`code.strip().upper()`); dừng ngay khi khớp, trả về `(index + 1, index + 1)`. Nếu duyệt hết mà không có, trả về `(None, len(orders))`.

### `count_status(orders, status)`
- **Input:** `orders` (`list[dict]`), `status` (`str`).
- **Output:** `int` — số đơn có trạng thái khớp với `status` (không phân biệt hoa thường, chuẩn hóa khoảng trắng/chữ thường).
- **Bẫy 1 & 3:** Trả về `0` nếu không có đơn nào khớp; không sửa `orders`.

### `orders_of(orders, buyer)`
- **Input:** `orders` (`list[dict]`), `buyer` (`str`).
- **Output:** `list[str]` — danh sách mã đơn của `buyer` (chuẩn hóa `buyer.strip().lower()`), giữ nguyên thứ tự xuất hiện trong `orders`.
- **Bẫy 1 & 3:** Trả về `[]` nếu khách chưa có đơn nào.

### `duplicate_codes(orders)`
- **Input:** `orders` (`list[dict]`).
- **Output:** `list[str]` — danh sách các mã đơn (chuẩn hóa `strip().upper()`) xuất hiện từ `2` lần trở lên, mỗi mã xuất hiện đúng `1` lần, sắp xếp tăng dần.
- **Bẫy 3, 4, 5:** Không có mã trùng trả về `[]`; mã xuất hiện 3 lần chỉ ghi 1 lần; chạy nhanh dưới 3 giây trên 200.000 đơn; không sửa `orders`.

### `handle(orders, line)`
- **Input:** `orders` (`list[dict]`), `line` (`str`).
- **Output:** `str` câu trả lời cho từng lệnh hoặc thông báo lỗi cú pháp.
- **Bẫy 1, 2, 3:**
  - Dòng rỗng / toàn khoảng trắng $\rightarrow$ `"Chưa nhập lệnh."`
  - Lệnh lạ (`XOA ...`) $\rightarrow$ `f"Lệnh không hợp lệ: {cmd_upper}"`
  - `TIM`, `DEM`, `KHACH` thiếu tham số $\rightarrow$ `"Thiếu thông tin. Cú pháp: TIM <mã đơn>"` / `"DEM <trạng thái>"` / `"KHACH <mã khách>"`
  - Không tìm thấy mã đơn $\rightarrow$ `f"Không tìm thấy {target_code} (đã xét {checked} đơn)."`
  - Khách chưa có đơn $\rightarrow$ `f"Khách {target_buyer} chưa có đơn."`
  - Không có mã trùng $\rightarrow$ `"Không có mã đơn trùng."`

---

## 2. Cách làm và trường hợp tốt nhất / xấu nhất của các hàm tra cứu

1. **`find_order(orders, code)` — Tìm kiếm tuần tự có dừng sớm:**
   - Duyệt từng phần tử từ đầu `orders`, chuẩn hóa `order["code"].strip().upper()` và so sánh với `target`.
   - **Tốt nhất:** Phần tử cần tìm nằm ngay ở vị trí đầu tiên (`1` bước xét).
   - **Xấu nhất:** Phần tử nằm ở cuối danh sách hoặc không tồn tại (`n` bước xét).

2. **`count_status(orders, status)` — Duyệt toàn bộ và đếm khớp:**
   - Chuẩn hóa trạng thái mục tiêu (`" ".join(status.strip().lower().split())`), duyệt hết `orders` và đếm số đơn có trạng thái khớp.
   - **Tốt nhất / Xấu nhất:** Luôn phải duyệt đủ `n` đơn để không bỏ sót đơn nào ở cuối danh sách (`n` phép duyệt).

3. **`orders_of(orders, buyer)` — Lọc tuần tự giữ thứ tự:**
   - Chuẩn hóa mã khách (`buyer.strip().lower()`), duyệt qua `orders` theo thứ tự và thu thập `order["code"]` của các đơn thuộc khách đó.
   - **Tốt nhất / Xấu nhất:** Luôn duyệt đủ `n` đơn (`n` phép duyệt).

4. **`duplicate_codes(orders)` — Sắp xếp bản sao mã đã chuẩn hóa rồi đếm đoạn liên tiếp:**
   - Tạo danh sách các mã đã chuẩn hóa, sắp xếp tăng dần bằng `sorted()`, sau đó duyệt qua một lượt để đếm số lần xuất hiện liên tiếp của từng mã; mã nào có `count >= 2` thì thêm vào kết quả đúng một lần.
   - **Tốt nhất:** `orders` rỗng hoặc ít phần tử; vẫn tốn chi phí sắp xếp `O(n log n)` trên bản sao.
   - **Xấu nhất:** `n` đơn lớn (ví dụ 200.000 đơn), chi phí sắp xếp `O(n log n)`.

---

## 3. So sánh hai cách làm `duplicate_codes` với 200.000 đơn & Mã giả

### So sánh (không dùng `set`, `dict`, `collections`)
- **So từng cặp (`O(n^2)`):** Với mỗi mã, duyệt lại phần còn lại để đếm. Khi `n = 200.000`, số phép so sánh lên tới hàng chục tỷ lần, mất hàng chục giây đến hàng phút (vượt xa giới hạn **3 giây**).
- **Sắp xếp bản sao (`O(n log n)`):** Copy & chuẩn hóa `n` mã, gọi `sorted()` (`O(n log n)`), rồi duyệt một lượt đếm đoạn giống nhau liên tiếp (`O(n)`). Với `n = 200.000`, chỉ mất khoảng **0.03 – 0.08 giây**, hoàn toàn đáp ứng yêu cầu `< 3 giây` mà không chạm vào `orders` gốc.

### Mã giả `duplicate_codes(orders)`
```text
HÀM duplicate_codes(orders):
    NẾU orders RỖNG:
        TRẢ VỀ []
    codes = SẮP_XẾP([order["code"].strip().upper() VỚI order TRONG orders])
    duplicates = []
    current = codes[0]
    run_len = 1

    VỚI i TỪ 1 ĐẾN len(codes) - 1:
        NẾU codes[i] == current:
            run_len += 1
        NGƯỢC LẠI:
            # Chốt đoạn của `current` đúng 1 lần khi chuyển sang mã mới
            NẾU run_len >= 2:
                thêm current VÀO duplicates
            current = codes[i]
            run_len = 1

    # Chốt đoạn cuối cùng sau vòng lặp (đảm bảo mỗi mã chỉ ghi 1 lần)
    NẾU run_len >= 2:
        thêm current VÀO duplicates

    TRẢ VỀ duplicates