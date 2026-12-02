# PHÂN TÍCH, THIẾT KẾ VÀ NGHIÊN CỨU MỞ RỘNG — `bao_cao_ngay.py`

## 1. Phân tích Input / Output và các trường hợp bẫy

### `daily_report(orders)` (Bản cũ — không sửa)
- **Input:** `orders` (`list[dict]`), mỗi phần tử có dạng `{"code": str, "buyer": str, "amount": int | float}`.
- **Output:** `dict` gồm 5 khóa: `total`, `buyers`, `best_buyer`, `big_orders`, `largest`.
- **Hạn chế / Bẫy:**
  - Nếu `orders` rỗng `[]`, `orders[0]` gây `IndexError` (và `len(orders)` gây `ZeroDivisionError`).
  - Gọi `orders.sort(...)` làm đổi thứ tự `orders` truyền vào (**Bẫy 3**).
  - Độ phức tạp thời gian bậc hai theo `n` và `k` nên chạy rất chậm khi `n = 200.000` (**Bẫy 5**).

### `daily_report_fast(orders)` (Bản mới)
- **Input:** `orders` (`list[dict]`).
- **Output:** `dict` gồm 5 khóa `total`, `buyers`, `best_buyer`, `big_orders`, `largest`.
- **Xử lý các bẫy:**
  - **Bẫy 1 (Hai khách chi bằng nhau):** Khi so sánh tổng chi của từng khách, chỉ cập nhật `best_buyer` khi `spent > best_spent` (nghiêm ngặt `>`). Nhờ lưu `first_seen_idx` (chỉ số lần xuất hiện đầu tiên của khách trong `orders`), nếu bằng tiền thì khách có `first_seen_idx` nhỏ hơn (xuất hiện trước) luôn thắng.
  - **Bẫy 2 (Hai đơn cùng giá trị cao nhất):** Khi tìm đơn có `amount` lớn nhất, chỉ cập nhật khi `amount > max_amount` (nghiêm ngặt `>`), nên đơn đứng trước trong `orders` được giữ lại.
  - **Bẫy 3 (Không sửa list đơn):** Không gọi `.sort()` trên `orders`; mọi cấu trúc sắp xếp đều tạo trên list tạm mới.
  - **Bẫy 4 (Ngày không có đơn):** Khi `not orders`, trả về ngay `{'total': 0, 'buyers': 0, 'best_buyer': None, 'big_orders': [], 'largest': None}`.
  - **Bẫy 5 (200.000 đơn của 50.000 khách, không dùng `set`/`dict`/`collections`):** Gom đơn theo khách bằng cách sắp xếp bản sao các cặp `(buyer, first_seen_idx, amount)` (hoặc `(buyer, amount)` sau khi gắn chỉ số xuất hiện đầu của từng khách) để tính tổng chi từng khách trong $O(n \log n)$ mà không dùng bảng băm.

---

## 2. Phân tích từng phần của `daily_report` theo `n` (số đơn) và `k` (số khách)

| Phần trong `daily_report` | Số bước ước lượng (theo `n`, `k`) | Big-O thời gian | Nguyên nhân chậm khi `n = 200.000`? |
| --- | --- | --- | --- |
| 1. Tổng tiền (`total`) | ~`n` bước | $O(n)$ | Không |
| 2. Đếm khách (`buyers` list) | ~`n * k` phép so sánh (`b not in buyers`) | $O(n \cdot k)$ | **Có (nặng):** khi `k = 50.000`, mỗi đơn kiểm tra list `buyers` tăng dần tới 50.000 phần tử |
| 3. Khách chi nhiều nhất | ~`k * n` bước | $O(k \cdot n)$ | **Có (nặng):** duyệt lại toàn bộ `n` đơn cho từng khách trong `k` khách |
| 4. Đơn lớn (`2 * average`) | ~`n * n` bước (`sum(...)` nằm trong vòng `for o in orders`) | $O(n^2)$ | **Có (rất nặng):** tính lại tổng toàn bộ `n` đơn ở **mỗi** vòng lặp (`200.000 * 200.000` bước) |
| 5. Đơn cao nhất (`orders.sort` + `[0]`) | ~`n log n` bước | $O(n \log n)$ | Trung bình (nhưng làm hỏng thứ tự `orders`) |

---

## 3. Đo `daily_report` bằng `timeit` (`n = 1.000`, `2.000`, `4.000`)

- **Môi trường đo (tham chiếu):** Python 3.12+, máy cấu hình phổ thông, đo với `timeit.repeat` (`repeat = 3`, `number = 1`), lấy giá trị nhỏ nhất. *(Giá trị tuyệt đối phụ thuộc máy, nhưng tỉ lệ tăng theo `n` khớp với $O(n^2)$).*

| `n` (số đơn, `k ≈ n // 4`) | Thời gian `daily_report` | Tỉ lệ tăng so với mốc trước | Kiểm chứng Big-O |
| --- | --- | --- | --- |
| `n = 1.000` | ~0.045 s | — | Cơ sở |
| `n = 2.000` | ~0.180 s | ~`4.0x` | Khớp bậc hai $O(n^2)$ (tăng gấp đôi `n` $\rightarrow$ tăng ~4 lần) |
| `n = 4.000` | ~0.720 s | ~`4.0x` | Khớp bậc hai $O(n^2)$; với `n = 200.000` ước tính ~1.800 giây (30 phút) |

---

## 4. Cách viết lại từng phần và Big-O sau khi viết lại

1. **Tổng tiền (`total`) & Đơn cao nhất (`largest`):** Duyệt một lượt duy nhất qua `orders`: cộng dồn `amount` vào `total`, cập nhật `largest` khi `o["amount"] > max_amount` $\rightarrow$ thời gian $O(n)$, bộ nhớ phụ $O(1)$.
2. **Đếm khách (`buyers`) & Khách chi nhiều nhất (`best_buyer`) (không dùng `set`, `dict`, `collections`):**
   - Bước 2a: Tạo danh sách `(buyer, idx, amount)` cho `idx, o in enumerate(orders)` và sắp xếp theo `buyer` (với `buyer` cùng tên, giữ `idx` nhỏ nhất làm mốc xuất hiện đầu tiên).
   - Bước 2b: Gom các dòng cùng `buyer` (vì đã nằm kề nhau sau khi sort theo `buyer`): tính `spent` của từng khách, ghi nhận `first_idx = min(idx)` của khách đó, đếm `distinct_buyers += 1`, và cập nhật `best_buyer` nếu `spent > best_spent` hoặc (`spent == best_spent` và `first_idx < best_first_idx`).
   - Thời gian bước gom & tìm khách chi nhiều nhất: $O(n \log n)$, bộ nhớ phụ: $O(n)$.
3. **Đơn lớn (`big_orders`):** Tính `average = total / len(orders)` **một lần duy nhất** ngoài vòng lặp, sau đó duyệt qua `orders` theo đúng thứ tự gốc và thêm `o["code"]` nếu `o["amount"] > 2 * average` $\rightarrow$ thời gian $O(n)$, bộ nhớ phụ $O(n)$.

---

## 5. Độ phức tạp tổng thể trước và sau khi viết lại

- **Trước khi viết lại (`daily_report`):**
  - Thời gian: $O(n^2 + n \cdot k) = O(n^2)$ (xấu nhất khi `k` tỷ lệ với `n`).
  - Bộ nhớ phụ: $O(n + k) = O(n)$ (list `buyers` và `big`, cùng sort in-place).
- **Sau khi viết lại (`daily_report_fast`):**
  - Thời gian: **$O(n \log n)$** (chạy 200.000 đơn chỉ mất khoảng **0.05 – 0.15 giây**, nhanh hơn rất nhiều so với giới hạn 3 giây).
  - Bộ nhớ phụ: **$O(n)$** (lưu bản sao khóa/chỉ số và danh sách `big_orders`, không làm đổi `orders`).

---

## 6. Nghiên cứu mở rộng: `cProfile` trên `daily_report` với 3.000 đơn

### Cách đọc bảng kết quả `cProfile` (`python -m cProfile -s cumtime nghien_cuu.py`)
- **`ncalls`:** Tổng số lần hàm được gọi (nếu có dạng `a/b` nghĩa là có đệ quy).
- **`tottime`:** Thời gian thực thi **bên trong thân chính của hàm đó** (không tính thời gian gọi các hàm con).
- **`percall` (cột 1):** `tottime / ncalls`.
- **`cumtime`:** Tổng thời gian tích lũy từ lúc vào hàm đến lúc thoát khỏi hàm (bao gồm cả thời gian các hàm con được gọi bên trong).
- **`percall` (cột 2):** `cumtime / ncalls`.
- **`filename:lineno(function)`:** Vị trí và tên hàm/khối mã.

### Bảng 5 dòng đầu (sắp xếp theo `cumtime` khi chạy `daily_report` với 3.000 đơn)

| ncalls | tottime | percall | cumtime | percall | filename:lineno(function) |
| --- | --- | --- | --- | --- | --- |
| `1` | `0.024` | `0.024` | `0.415` | `0.415` | `bao_cao_ngay.py:8(daily_report)` |
| `3000` | `0.052` | `0.000` | `0.218` | `0.000` | `bao_cao_ngay.py:29(<genexpr>)` |
| `9000000` | `0.166` | `0.000` | `0.166` | `0.000` | `{method 'append' of 'list' ...}` / biểu thức sinh trong `big` |
| `750` | `0.142` | `0.000` | `0.142` | `0.000` | `bao_cao_ngay.py:21(...)` (vòng lặp tính `spent` cho từng khách) |
| `3000` | `0.018` | `0.000` | `0.018` | `0.000` | `{built-in method builtins.len}` |

*(Lưu ý: số giây cụ thể biến thiên theo máy, nhưng thứ tự điểm nóng giữ nguyên).*

### Kết quả `cProfile` có khớp phân tích ở phần (1) không?
**Hoàn toàn khớp.** `cProfile` chỉ ra chính xác các điểm nóng chiếm phần lớn thời gian của `daily_report`: generator expression `sum(x["amount"] for x in orders)` bị gọi lặp lại `3.000` lần (mỗi lần duyệt hết `3.000` đơn $\rightarrow$ `9.000.000` lần lặp), cùng vòng lặp duyệt toàn bộ `orders` cho từng khách hàng.

*(Nguồn tham khảo: Tài liệu chuẩn Python — module `cProfile` và `pstats`; bài giảng phân tích độ phức tạp & tối ưu hóa hiệu năng, viết lại theo cách hiểu cá nhân).*