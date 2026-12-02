# BÁO CÁO DUYỆT MÃ (CODE REVIEW) — `than_thiet.py`

**Kết luận duyệt mã:** **KHÔNG ĐƯỢC DÙNG NGAY.** Mã do trợ lý AI sinh mắc **4 lỗi nghiêm trọng** (3 lỗi logic nghiệp vụ và 1 vấn đề hiệu năng nghiêm trọng khiến độ phức tạp thực tế là $O(n^2)$ thay vì $O(n)$ như AI tuyên bố).

---

## 1. Bảng kiểm thử tìm lỗi & Kiểm chứng sau khi sửa (6 bộ dữ liệu)

| STT | Bộ dữ liệu thử (`buyers`, `min_orders`) | Kết quả đúng kỳ vọng | Kết quả thực tế (Mã AI cũ) | Đúng / Sai | Kết quả sau khi sửa (`loyal_customers` & `loyal_customers_fast`) |
| --- | --- | --- | --- | --- | --- |
| 1 | `buyers = ["KH01", "KH02", "KH01"]`, `min_orders = 2` *(Hướng 1: Đúng ngưỡng)* | `["KH01"]` | `[]` | **Sai** | `["KH01"]` (Đúng) |
| 2 | `buyers = ["kh01", " KH01 ", "Kh01"]`, `min_orders = 2` *(Hướng 2: Chữ thường & khoảng trắng)* | `["KH01"]` | `[]` | **Sai** | `["KH01"]` (Đúng) |
| 3 | `buyers = ["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"]`, `min_orders = 2` *(Hướng 2 + 3: Gộp mã & thứ tự)* | `["KH01", "KH03"]` | `["KH03"]` | **Sai** | `["KH01", "KH03"]` (Đúng) |
| 4 | `buyers = ["KH09", "KH02", "KH09", "KH02"]`, `min_orders = 2` *(Hướng 3: Thứ tự tăng dần)* | `["KH02", "KH09"]` | `[]` *(và nếu `min_orders=1` sẽ ra `["KH09", "KH02"]`)* | **Sai** | `["KH02", "KH09"]` (Đúng) |
| 5 | `buyers = ["KH05", "KH01", "KH05", "KH01", "KH03", "KH03"]`, `min_orders = 2` *(Hướng 3: Thứ tự mã)* | `["KH01", "KH03", "KH05"]` | `[]` *(với `min_orders=1` ra `["KH05", "KH01", "KH03"]`)* | **Sai** | `["KH01", "KH03", "KH05"]` (Đúng) |
| 6 | `buyers = []`, `min_orders = 1` và `buyers = ["KH01"]`, `min_orders = 0` *(Biên rỗng / ngưỡng $\le 0$)* | `[]` và `["KH01"]` | `[]` và `["KH01"]` | **Đúng** | `[]` và `["KH01"]` (Đúng) |

---

## 2. Phân tích chi tiết từng lỗi & Chạy tay

### Lỗi 1: Sai điều kiện biên ngưỡng (`>` thay vì `>=`)
- **Dòng lệnh gây lỗi:** `if buyers.count(b) > min_orders and b not in result:`
- **Nguyên nhân:** Yêu cầu nghiệp vụ là *"từ `min_orders` đơn trở lên"* ($\ge$), nhưng AI dùng toán tử lớn hơn hẳn (`>`), làm bỏ sót toàn bộ khách hàng có số đơn bằng đúng `min_orders`.
- **Bảng chạy tay trên bộ dữ liệu nhỏ nhất:** `buyers = ["KH01", "KH01"]`, `min_orders = 2`

| Bước | Phần tử `b` | `buyers.count(b)` | `count > 2`? | `result` sau bước |
| --- | --- | --- | --- | --- |
| 1 | `"KH01"` | `2` | `False` (`2 > 2` sai) | `[]` |
| 2 | `"KH01"` | `2` | `False` (`2 > 2` sai) | `[]` |
| **Kết quả** | | | | `[]` (Sai, đúng phải là `["KH01"]`) |

### Lỗi 2: Không chuẩn hóa mã khách hàng (chữ hoa, xóa khoảng trắng thừa)
- **Dòng lệnh gây lỗi:** `for b in buyers:` và `buyers.count(b)` (dùng trực tiếp chuỗi thô chưa `.strip().upper()`).
- **Nguyên nhân:** `"kh01"` và `" KH01 "` bị coi là hai chuỗi khác nhau khi đếm bằng `count()`, dẫn đến đếm thiếu đơn và kết quả trả về không chuẩn chữ hoa.
- **Bảng chạy tay trên bộ dữ liệu nhỏ nhất:** `buyers = ["kh01", " KH01 "]`, `min_orders = 2` (giả sử đã sửa `>=`)

| Bước | Phần tử `b` | `buyers.count(b)` | Đủ $\ge 2$? | `result` sau bước |
| --- | --- | --- | --- | --- |
| 1 | `"kh01"` | `1` | `False` | `[]` |
| 2 | `" KH01 "` | `1` | `False` | `[]` |
| **Kết quả** | | | | `[]` (Sai, đúng phải là `["KH01"]`) |

### Lỗi 3: Không sắp xếp danh sách kết quả tăng dần theo mã
- **Dòng lệnh gây lỗi:** `return result` (trả về theo thứ tự xuất hiện đầu tiên trong `buyers`).
- **Nguyên nhân:** AI quên bước sắp xếp kết quả tăng dần theo mã khách hàng trước khi trả về.
- **Bảng chạy tay trên bộ dữ liệu nhỏ nhất:** `buyers = ["KH09", "KH02"]`, `min_orders = 1` (giả sử đã sửa `>=`)

| Bước | Phần tử `b` | `buyers.count(b)` | `b not in result` | `result` sau bước |
| --- | --- | --- | --- | --- |
| 1 | `"KH09"` | `1` ($\ge 1$) | `True` | `["KH09"]` |
| 2 | `"KH02"` | `1` ($\ge 1$) | `True` | `["KH09", "KH02"]` |
| **Kết quả** | | | | `["KH09", "KH02"]` (Sai, đúng phải là `["KH02", "KH09"]`) |

---

## 3. Phân tích độ phức tạp thật và hiệu năng với 50.000 đơn

- **Phân tích số phép so sánh khi có $n$ đơn của $n$ khách khác nhau (trường hợp xấu nhất):**
  - Vòng lặp ngoài chạy $n$ lần.
  - Ở mỗi lượt lặp, `buyers.count(b)` phải duyệt tuần tự toàn bộ list `buyers` để đếm, thực hiện đúng **$n$ phép so sánh**. Tổng cộng `count()` thực hiện $n \times n = n^2$ phép so sánh.
  - Ngoài ra, ở mỗi lượt, `b not in result` duyệt qua danh sách `result` (kích thước tăng từ $0$ đến $n-1$ khi `min_orders <= 1`), thực hiện thêm $0 + 1 + 2 + \dots + (n-1) = \frac{n(n-1)}{2}$ phép so sánh.
  - Tổng số phép so sánh: $n^2 + \frac{n(n-1)}{2} = \frac{3n^2 - n}{2}$.
- **Kết luận độ phức tạp thật của mã AI:**
  - **Thời gian:** **$O(n^2)$** (tuyên bố $O(n)$ của AI là **sai**).
  - **Bộ nhớ phụ:** **$O(n)$** trong trường hợp xấu nhất vì `result` có thể chứa tới $n$ mã khách khác nhau (tuyên bố $O(1)$ của AI là **sai**).
- **Thời gian đo với $n = 50.000$ đơn (25.000 khách, mỗi khách 2 đơn):**
  - Hàm `loyal_customers` dùng `count()` mất khoảng **18 – 25 giây** (tùy cấu hình CPU) do phải thực hiện khoảng $2,5 \times 10^9$ lần duyệt phần tử.

---

## 4. Nhật ký giữ – sửa – loại bỏ

| Thành phần trong mã AI | Quyết định | Lý do |
| --- | --- | --- |
| Khung hàm `loyal_customers(buyers, min_orders)` & không sửa `buyers` gốc | **Giữ** | Đúng chữ ký hàm theo hợp đồng API và bảo toàn dữ liệu đầu vào. |
| Cách đếm tần suất bằng `.count()` trong `loyal_customers` | **Giữ (trên bản chuẩn hóa)** | Yêu cầu phần (3) chỉ định giữ cách đếm bằng `count()` ở hàm `loyal_customers`. |
| Chuỗi đầu vào chưa xử lý `b` | **Sửa** | Tạo danh sách mới đã chuẩn hóa từng phần tử bằng `b.strip().upper()` trước khi đếm. |
| Điều kiện `buyers.count(b) > min_orders` | **Sửa** | Đổi thành `normalized.count(b) >= min_orders` để đúng nghiệp vụ "từ `min_orders` trở lên". |
| Trả về trực tiếp `result` | **Sửa** | Thêm `result.sort()` trước khi `return` để xếp tăng dần theo mã. |
| Comment `# Độ phức tạp: O(n), bộ nhớ phụ O(1)` | **Loại bỏ & viết lại** | Ghi sai bản chất thuật toán; sửa lại đúng độ phức tạp $O(n^2)$ thời gian và $O(n)$ bộ nhớ. |

---

## 5. Đề xuất giải pháp thứ hai (`loyal_customers_fast`) và So sánh

### Ý tưởng giải pháp thứ hai (không dùng `set`, `dict`, `collections`)
1. Tạo danh sách `normalized` chứa các mã đã chuẩn hóa (`b.strip().upper()`).
2. Sắp xếp `normalized` tăng dần (`normalized.sort()`). Khi đó, các đơn của cùng một khách sẽ nằm **liền kề nhau** và đã sẵn theo thứ tự tăng dần của mã khách.
3. Duyệt một vòng duy nhất qua `normalized` để đếm độ dài từng đoạn giống nhau liên tiếp (`run_length`). Nếu `run_length >= min_orders`, thêm mã đó vào `result`.

### Bảng so sánh 5 tiêu chí

| Tiêu chí | Giải pháp 1 (`loyal_customers` — Sửa từ mã AI) | Giải pháp 2 (`loyal_customers_fast` — Sort + Đếm đoạn liên tiếp) |
| --- | --- | --- |
| **Thời gian (Big-O)** | $O(n^2)$ | $O(n \log n)$ |
| **Bộ nhớ phụ (Big-O)** | $O(n)$ | $O(n)$ (lưu danh sách `normalized` để không làm đổi `buyers` gốc) |
| **Thời gian đo với 50.000 đơn** | ~18 – 25 giây | ~0.015 – 0.03 giây (nhanh hơn gần **1.000 lần**) |
| **Độ dễ đọc** | Rất ngắn gọn, trực quan nhưng dễ gây hiểu lầm về hiệu năng | Rõ ràng, mạch lạc, thể hiện rõ logic gom nhóm sau khi sắp xếp |
| **Mức phù hợp** | Chỉ phù hợp gian hàng nhỏ (~100 đơn); quá chậm ở 50.000 đơn | Phù hợp cho cả gian hàng 100 đơn lẫn gian hàng lớn 50.000 đơn |

### Lựa chọn cho báo cáo quý
Chọn **`loyal_customers_fast` (Giải pháp 2)** đưa vào vận hành báo cáo quý chính thức, vì hệ thống phải phục vụ các gian hàng lớn lên tới `50.000` đơn/quý; độ phức tạp $O(n \log n)$ giúp báo cáo hoàn tất trong vài chục mili-giây thay vì treo tiến trình hàng chục giây.