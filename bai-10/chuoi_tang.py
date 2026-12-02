def longest_growth_streak(revenues: list[int | float]) -> tuple[int, int | None, int]:
    """
    Tìm chuỗi ngày doanh thu tăng liên tiếp dài nhất bằng 1 lượt duyệt (O(n) thời gian, O(1) bộ nhớ phụ).
    Trả về (max_len, best_start_day, comparisons), với ngày bắt đầu tính từ 1.
    """
    n = len(revenues)
    if n == 0:
        return 0, None, 0

    best_len = 1
    best_start = 1
    curr_len = 1
    curr_start = 1
    comparisons = 0

    # Duyệt 1 lượt từ ngày 2 (chỉ số 1), mỗi cặp liền kề so sánh đúng 1 lần -> tổng n - 1 lần.
    for idx in range(1, n):
        comparisons += 1
        if revenues[idx] > revenues[idx - 1]:
            curr_len += 1
            # Cập nhật ngay khi curr_len vượt hẳn best_len (dùng '>' để giữ chuỗi sớm hơn khi bằng nhau).
            if curr_len > best_len:
                best_len = curr_len
                best_start = curr_start
        else:
            curr_len = 1
            curr_start = idx + 1

    return best_len, best_start, comparisons


def streak_message(revenues: list[int | float]) -> str:
    """Trả về thông báo chuỗi tăng dài nhất theo đúng yêu cầu nghiệp vụ và 5 bẫy dữ liệu."""
    best_len, best_start, _ = longest_growth_streak(revenues)

    if best_start is None:
        return "Chưa có dữ liệu doanh thu."

    if best_len < 2:
        return "Chưa có hai ngày liên tiếp nào doanh thu tăng."

    best_end = best_start + best_len - 1
    return f"Chuỗi tăng dài nhất: {best_len} ngày, từ ngày {best_start} đến ngày {best_end}."