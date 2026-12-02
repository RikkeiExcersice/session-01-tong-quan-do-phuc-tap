# PHÂN TÍCH, THIẾT KẾ VÀ NGHIÊN CỨU MỞ RỘNG — `do_tang.py`

## 1. Phân tích Input / Output và các trường hợp bẫy

### `check_measurements(measurements)`
- **Input:** `measurements` — danh sách các bộ `(n, steps)` (mỗi phần tử là tuple/pair gồm kích thước dữ liệu `n` và số bước thực thi).
- **Output:** Trả về một `list` mới chứa các cặp `(n, steps)` đã sắp xếp theo `n` tăng dần. Nếu dữ liệu không hợp lệ, raise `ValueError` với thông báo tương ứng:
  - **Bẫy 1 (`len < 3`):** `raise ValueError("Cần ít nhất 3 lần đo.")`
  - **Bẫy 3 (`steps <= 0` hoặc `n <= 0`):** `raise ValueError("Số bước phải lớn hơn 0.")`
  - **Bẫy 2 (`n` không tăng gấp đôi):** Sau khi sắp xếp theo `n` tăng dần, với mọi cặp liên tiếp `(n_i, n_{i+1})`, nếu `n_{i+1} != 2 * n_i` thì `raise ValueError("Các lần đo phải có n tăng gấp đôi.")`.
  - **Bẫy 4 (Không theo thứ tự):** Sắp xếp bản sao theo `n` tăng dần mà không sửa `measurements` gốc.

### `growth_ratios(measurements)`
- **Input:** `measurements` — danh sách các lần đo `(n, steps)`.
- **Output:** `list[float]` độ dài `m - 1`, trong đó phần tử thứ `i` là `round(steps_{i+1} / steps_i, 2)` trên danh sách đã được kiểm tra và sắp xếp theo `n` tăng dần. Nếu số đo không hợp lệ, lỗi `ValueError` từ `check_measurements` được truyền ra ngoài.

### `classify(measurements)`
- **Input:** `measurements` — danh sách các lần đo `(n, steps)`.
- **Output:** `str` là một trong các nhãn: `"O(1)"`, `"O(log n)"`, `"O(n)"`, `"O(n log n)"`, `"O(n^2)"`, hoặc `"Không xác định"`.
- **Quy tắc (áp dụng đúng thứ tự từ trên xuống, dừng tại dòng thỏa mãn đầu tiên):**
  1. Mọi lần đo có cùng số bước (`len(set(steps)) == 1`) $\rightarrow$ `"O(1)"`
  2. Có tỉ lệ nhỏ hơn `1.0` (`any(r < 1.0 for r in ratios)`) $\rightarrow$ `"Không xác định"` (Bẫy 5)
  3. Trung bình cộng `r < 1.5` $\rightarrow$ `"O(log n)"`
  4. Trung bình cộng `r < 2.15` $\rightarrow$ `"O(n)"`
  5. Trung bình cộng `r < 3.0` $\rightarrow$ `"O(n log n)"`
  6. Trung bình cộng `r < 5.0` $\rightarrow$ `"O(n^2)"`
  7. Còn lại $\rightarrow$ `"Không xác định"` (Bẫy 5 — tăng quá nhanh)

### `report_line(name, measurements)`
- **Input:** `name` (`str`, tên báo cáo), `measurements`.
- **Output:** `str`:
  - Trường hợp hợp lệ: `f"{name}: {label} (tỉ lệ trung bình {avg_ratio:.2f})"`
  - Trường hợp `ValueError`: `f"{name}: số đo không hợp lệ - {err}"`

---

## 2. Tỉ lệ số bước khi `n` tăng từ 1.000 lên 2.000 và ý nghĩa các ngưỡng

Theo quy ước số bước của Lesson 02 khi `n` tăng từ `1.000` lên `2.000` (số lần chia đôi tăng từ `9` lên `10`):
- **`O(1)`:** `1 / 1 = 1.00` (hoặc tỉ lệ thực nghiệm ~`1.00`)
- **`O(log n)`:** `10 / 9 ≈ 1.11` (thực tế trên `tim_don` là `1.09`)
- **`O(n)`:** `2000 / 1000 = 2.00` (thực tế trên `tong_doanh_thu` là `2.00`)
- **`O(n log n)`:** `(2000 * 10) / (1000 * 9) = 20000 / 9000 ≈ 2.22` (thực tế trên `xep_hang` là `2.18`)
- **`O(n^2)`:** `(2000 * 2000) / (1000 * 1000) = 4.00` (thực tế trên `don_trung` là `4.00`)

### Vì sao các ngưỡng `1.5`, `2.15`, `3`, `5` tách được các lớp?
- **`1.5` (giữa `O(log n)` ~ `1.11` và `O(n)` ~ `2.00`):** Nằm ở khoảng giữa `1.11` và `2.00`, có vùng đệm cho nhiễu đo lường nhỏ của thuật toán logarit mà không chạm tới mức tăng gấp đôi của tuyến tính.
- **`2.15` (giữa `O(n)` ~ `2.00` và `O(n log n)` ~ `2.22`):** `O(n)` có tỉ lệ lý thuyết `2.00` (có thể dao động nhẹ quanh `2.00`), còn `O(n log n)` có tỉ lệ lý thuyết `2.22` (và khoảng `2.18` trên bộ số liệu mẫu). Ngưỡng `2.15` đặt ngay giữa hai mức này để phân tách chúng.
- **`3` (giữa `O(n log n)` ~ `2.22` và `O(n^2)` ~ `4.00`):** Điểm giữa tương đối rộng giữa vùng `~2.2` và `4.0`, hấp thụ sai số biến thiên của `n log n` mà không lấn sang bậc hai.
- **`5` (trên `O(n^2)` ~ `4.00`):** Cho phép dao động hợp lý quanh `4.00` đối với `O(n^2)`, đồng thời đẩy các trường hợp tăng bùng nổ (`>= 5`, như hàm mũ hoặc dữ liệu dị thường) vào `"Không xác định"`.

---

## 3. Vì sao `check_measurements` phải trả về bản sao?

1. **Bảo toàn dữ liệu của người gọi (Bẫy 4):** Nếu sắp xếp trực tiếp (`measurements.sort()`), thứ tự ban đầu của danh sách người gọi bị thay đổi vĩnh viễn, làm sai lệch các lần kiểm tra hoặc hiển thị sau đó.
2. **An toàn khi tái sử dụng nhiều hàm:** `growth_ratios`, `classify`, và `report_line` đều gọi `check_measurements`; trả về bản sao giúp mỗi bước xử lý có danh sách chuẩn hóa theo `n` tăng dần mà không gây tác dụng phụ (side effect) chéo giữa các lời gọi.

---

## 4. Độ phức tạp theo `m` (số lần đo)

| Hàm | Thời gian (Big-O) | Bộ nhớ phụ (Big-O) |
| --- | --- | --- |
| `check_measurements(measurements)` | $O(m \log m)$ | $O(m)$ |
| `growth_ratios(measurements)` | $O(m \log m)$ | $O(m)$ |
| `classify(measurements)` | $O(m \log m)$ | $O(m)$ |
| `report_line(name, measurements)` | $O(m \log m)$ | $O(m)$ |

---

## 5. Nghiên cứu mở rộng: Đo thời gian thực tế (`time.perf_counter` vs `timeit`)

### Sự khác nhau giữa `time.perf_counter` và `timeit`
- **`time.perf_counter()`** là đồng hồ đo hiệu năng có độ phân giải cao nhất khả dụng trên hệ thống (bao gồm cả thời gian ngủ/chờ hệ thống nếu có, phù hợp đo khoảng thời gian ngắn). Bạn tự viết vòng lặp, gọi `perf_counter()` trước và sau đoạn mã rồi trừ nhau.
- **`timeit`** (hàm `timeit.timeit` / `timeit.repeat`) là module chuyên dụng xây dựng sẵn trên `perf_counter`, tự động tắt bộ thu gom rác (`gc`) tạm thời trong lúc đo, hỗ trợ chạy lặp `number` lần và `repeat` đợt để giảm nhiễu thống kê.

### Vì sao khi đo nên chạy lặp nhiều lần và lấy thời gian nhỏ nhất?
- Hệ điều hành luôn chạy nhiều tiến trình nền, ngắt CPU, cache miss, hoặc biến thiên xung nhịp (turbo boost). Các yếu tố này thường làm thời gian đo **bị kéo dài thêm** (nhiễu dương), hiếm khi làm nhanh hơn giới hạn phần cứng thực tế.
- Chạy lặp nhiều lần và lấy **giá trị nhỏ nhất (`min`)** giúp chọn ra lần đo ít bị nhiễu hệ thống nhất, phản ánh sát nhất tốc độ thực thi thuần túy của thuật toán.

### Vì sao phân loại bằng thời gian kém ổn định hơn bằng số bước?
- **Số bước** là đại lượng rời rạc, xác định và bất biến theo phần cứng: cùng một thuật toán và cùng `n`, số bước luôn giống nhau trên mọi máy.
- **Thời gian thực thi** phụ thuộc vào nhiều yếu tố ngoại lai: tải CPU tại thời điểm đo, trạng thái cache/RAM, Python garbage collection, hoặc độ dài chuỗi/dữ liệu. Cùng một lớp `O(n)`, các yếu tố này có thể làm tỉ lệ thời gian giữa hai mốc `n` lệch khỏi `2.00` (ví dụ `1.4` hoặc `2.8`), khiến `classify` dựa trên thời gian dễ xếp nhầm lớp.

*(Nguồn tham khảo: Tài liệu chuẩn Python — `time.perf_counter` và `timeit`; bài giảng phân tích độ phức tạp & đo hiệu năng Lesson 02–03, trình bày lại theo cách hiểu cá nhân).*