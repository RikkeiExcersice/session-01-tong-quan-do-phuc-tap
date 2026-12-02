# PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP ĐỐI SOÁT ĐƠN — `doi_soat.py`

## 1. Phân tích Input / Output và các trường hợp bẫy

### Các hàm `same_orders_v1(ours, carrier)` và `same_orders_v2(ours, carrier)`
- **Input:**
  - `ours`: `list[str]`, danh sách mã đơn phía Shopee.
  - `carrier`: `list[str]`, danh sách mã đơn phía đơn vị vận chuyển (có thể viết thường hoặc thừa khoảng trắng).
- **Output:** `bool` (`True` nếu hai danh sách có cùng tập mã đã chuẩn hóa và cùng tần suất từng mã, không phân biệt thứ tự; ngược lại `False`).
- **Xử lý các bẫy:**
  - **Bẫy 1 (Khác thứ tự, khác cách viết):** Chuẩn hóa từng mã bằng `normalize_code(code)` trước khi đối chiếu, bỏ qua thứ tự xuất hiện.
  - **Bẫy 2 (Cùng tập mã nhưng khác số lần):** Ví dụ `["DH9001", "DH9001", "DH9002"]` và `["DH9001", "DH9002", "DH9002"]` phải trả về `False` vì tần suất của `DH9001` là `2` và `1`, `DH9002` là `1` và `2`.
  - **Bẫy 3 (Khác số đơn):** Nếu `len(ours) != len(carrier)` thì trả về `False` ngay lập tức.
  - **Bẫy 4 (Hai bên chưa có đơn):** Nếu cả `ours` và `carrier` đều rỗng (`len == 0`), trả về `True`.
  - **Bẫy 5 (50.000 đơn mỗi bên, không sửa dữ liệu):** Không gọi `.sort()` hay `.remove()` trực tiếp trên `ours` hoặc `carrier`; chỉ làm việc trên danh sách mới tạo ra.

### Hàm `reconcile_message(ours, carrier)`
- **Input:** `ours` (`list[str]`), `carrier` (`list[str]`).
- **Output:** `str` theo đúng quy tắc:
  - **Bẫy 4 (`len(ours) == 0` và `len(carrier) == 0`):** `"Chưa có đơn để đối soát."`
  - **Bẫy 3 (`len(ours) != len(carrier)`):** `f"Lệch: số đơn khác nhau ({len(ours)} và {len(carrier)})."`
  - **Khi cùng số lượng `n = len(ours)` (`n > 0`):** Dùng giải pháp đã chọn (`same_orders_v1`):
    - Nếu `True`: `f"Khớp {len(ours)} đơn."`
    - Nếu `False`: `"Lệch: có mã đơn không khớp."`

---

## 2. Đề xuất hai giải pháp (không dùng `set`, `dict`, `collections`)

### Giải pháp 1 (`same_orders_v1`): Chuẩn hóa, sắp xếp cả hai danh sách rồi so sánh bằng nhau
- **Ý tưởng (2–3 câu):** Sau khi kiểm tra độ dài bằng nhau, tạo hai danh sách mới gồm các mã đã qua `normalize_code` và sắp xếp cả hai tăng dần bằng `sorted()`. Khi hai danh sách có cùng các mã với cùng số lần xuất hiện, danh sách đã sắp xếp của chúng sẽ giống hệt nhau từng vị trí. Cách này tận dụng thuật toán Timsort $O(n \log n)$ của Python nên chạy rất nhanh trên 50.000 đơn.
- **Minh họa trên ví dụ mục 1 (`n = 5`):**
  - `ours` chuẩn hóa & sort $\rightarrow$ `["DH9001", "DH9002", "DH9003", "DH9004", "DH9005"]`
  - `carrier` chuẩn hóa & sort $\rightarrow$ `["DH9001", "DH9002", "DH9003", "DH9004", "DH9005"]`
  - Hai list bằng nhau $\rightarrow$ `True`.
- **Mã giả:**
  ```text
  HÀM same_orders_v1(ours, carrier):
      NẾU len(ours) != len(carrier):
          TRẢ VỀ False
      NẾU len(ours) == 0:
          TRẢ VỀ True
      norm_ours = SẮP_XẾP([normalize_code(x) VỚI x TRONG ours])
      norm_carrier = SẮP_XẾP([normalize_code(x) VỚI x TRONG carrier])
      TRẢ VỀ norm_ours == norm_carrier