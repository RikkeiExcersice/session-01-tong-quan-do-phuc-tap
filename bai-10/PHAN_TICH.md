# Phân tích và thiết kế giải pháp — Bài 10: Chuỗi ngày doanh thu tăng liên tiếp của gian hàng Shopee

## 1. Phân tích Input / Output

### 1.1. `longest_growth_streak(revenues)`
- **Input:** `revenues: list[int | float]` — danh sách doanh thu theo từng ngày (ngày 1 ở vị trí chỉ số `0`).
- **Output bình thường:** `tuple[int, int | None, int]` gồm `(max_len, start_day, comparisons)`:
  - `max_len`: số ngày của chuỗi tăng liên tiếp dài nhất.
  - `start_day`: ngày bắt đầu của chuỗi đó (đánh số từ `1`).
  - `comparisons`: số lần so sánh doanh thu giữa hai ngày liền kề (luôn bằng $\max(0, n - 1)$).
- **Xử lý bẫy:**
  - **Bẫy 1 (Hai ngày bằng nhau):** `[9, 8, 6, 6, 2]` -> không có ngày nào cao hơn hẳn ngày trước -> trả về `(1, 1, 4)`.
  - **Bẫy 2 (Hai chuỗi dài bằng nhau):** `[5, 7, 9, 3, 4, 6]` -> chọn chuỗi **sớm hơn** (ngày 1 đến ngày 3) -> trả về `(3, 1, 5)`.
  - **Bẫy 3 (Chuỗi kéo dài tới ngày cuối):** `[4, 6, 2, 3, 5, 8]` -> chuỗi ngày 3 đến ngày 6 (4 ngày) được cập nhật ngay khi tăng tới ngày cuối -> trả về `(4, 3, 5)`.
  - **Bẫy 4 (Chỉ có một ngày):** `[10]` -> không thực hiện phép so sánh nào -> trả về `(1, 1, 0)`.
  - **Bẫy 5 (Chưa có dữ liệu):** `[]` -> trả về `(0, None, 0)`.

### 1.2. `streak_message(revenues)`
- **Input:** `revenues: list[int | float]`.
- **Output bình thường:** `str` theo mẫu `"Chuỗi tăng dài nhất: L ngày, từ ngày S đến ngày E."` (với `E = S + L - 1`).
- **Xử lý bẫy:**
  - **Bẫy 1 & Bẫy 4 (`max_len == 1`):** Trả về `"Chưa có hai ngày liên tiếp nào doanh thu tăng."`.
  - **Bẫy 2:** Trả về `"Chuỗi tăng dài nhất: 3 ngày, từ ngày 1 đến ngày 3."` (ưu tiên chuỗi sớm hơn).
  - **Bẫy 3:** Trả về `"Chuỗi tăng dài nhất: 4 ngày, từ ngày 3 đến ngày 6."`.
  - **Bẫy 5 (`revenues == []`):** Trả về `"Chưa có dữ liệu doanh thu."`.

---

## 2. Thiết kế giải pháp

- **Các biến cần giữ trong một lượt duyệt (sau khi loại trường hợp rỗng `n == 0`):**
  - `curr_len`: độ dài chuỗi tăng hiện tại đang xét (khởi tạo `1`).
  - `curr_start`: ngày bắt đầu (tính từ `1`) của chuỗi hiện tại đang xét (khởi tạo `1`).
  - `best_len`: độ dài chuỗi tăng dài nhất đã gặp từ đầu tới hiện tại (khởi tạo `1`).
  - `best_start`: ngày bắt đầu (tính từ `1`) của chuỗi dài nhất đã gặp (khởi tạo `1`).
  - `comparisons`: số lần so sánh cặp ngày liền kề (khởi tạo `0`).
- **Thời điểm cập nhật `best_len` và `best_start`:**
  - Tại mỗi bước `idx` (từ `1` đến `n - 1`), khi `revenues[idx] > revenues[idx - 1]`, ta tăng `curr_len += 1` và kiểm tra **ngay lập tức** `if curr_len > best_len:` để cập nhật `best_len = curr_len` và `best_start = curr_start`.
- **Vì sao cập nhật như vậy xử lý được Bẫy 3 (và cả Bẫy 2):**
  - Vì `best_len` được cập nhật **ngay ở từng ngày chuỗi đang mở rộng** chứ không chờ đến lúc chuỗi bị ngắt bởi một ngày giảm/bằng, nên dù chuỗi tăng kéo dài tới tận phần tử cuối cùng `idx = n - 1` (như `[4, 6, 2, 3, 5, 8]`), kết quả vẫn đã được ghi nhận đầy đủ mà không cần xử lý bù sau vòng lặp.
  - Đồng thời, dùng điều kiện nghiêm ngặt `curr_len > best_len` (không dùng `>=`) giúp giữ nguyên `best_start` của chuỗi sớm hơn khi gặp một chuỗi phía sau có cùng độ dài (Bẫy 2).

---

## 3. Bảng chạy tay trên ví dụ ở mục 1

Dữ liệu: `revenues = [12, 15, 15, 18, 21, 25, 20, 22, 30]` (`n = 9`).

| Ngày (1-based) | `idx` | Doanh thu | So sánh với ngày trước | `curr_len` | `curr_start` | `best_len` | `best_start` | `comparisons` |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Ngày 1 (khởi tạo) | `0` | `12` | — | `1` | `1` | `1` | `1` | `0` |
| Ngày 2 | `1` | `15` | `15 > 12` (Đúng) | `2` | `1` | `2` | `1` | `1` |
| Ngày 3 | `2` | `15` | `15 > 15` (Sai) | `1` | `3` | `2` | `1` | `2` |
| Ngày 4 | `3` | `18` | `18 > 15` (Đúng) | `2` | `3` | `2` | `1` | `3` |
| Ngày 5 | `4` | `21` | `21 > 18` (Đúng) | `3` | `3` | `3` | `3` | `4` |
| Ngày 6 | `5` | `25` | `25 > 21` (Đúng) | `4` | `3` | `4` | `3` | `5` |
| Ngày 7 | `6` | `20` | `20 > 25` (Sai) | `1` | `7` | `4` | `3` | `6` |
| Ngày 8 | `7` | `22` | `22 > 20` (Đúng) | `2` | `7` | `4` | `3` | `7` |
| Ngày 9 | `8` | `30` | `30 > 22` (Đúng) | `3` | `7` | `4` | `3` | `8` |

Kết thúc vòng lặp trả về `(best_len, best_start, comparisons) = (4, 3, 8)`.

---

## 4. Mã giả của `longest_growth_streak`

```text
HÀM longest_growth_streak(revenues):
    n <- độ dài của revenues
    NẾU n == 0:
        TRẢ VỀ (0, None, 0)

    best_len <- 1
    best_start <- 1
    curr_len <- 1
    curr_start <- 1
    comparisons <- 0

    VỚI idx TỪ 1 ĐẾN n - 1:
        comparisons <- comparisons + 1
        NẾU revenues[idx] > revenues[idx - 1]:
            curr_len <- curr_len + 1
            NẾU curr_len > best_len:
                best_len <- curr_len
                best_start <- curr_start
        NGƯỢC LẠI:
            curr_len <- 1
            curr_start <- idx + 1

    TRẢ VỀ (best_len, best_start, comparisons)