"""Phân loại độ phức tạp của báo cáo từ các lần đo số bước, cho nhóm hiệu năng của Shopee."""


def _average(values):
    """Tính trung bình cộng của một danh sách số khác rỗng."""
    return sum(values) / len(values)


def check_measurements(measurements):
    """Trả về bản sao các lần đo đã xếp theo n tăng dần; báo ValueError nếu số đo không hợp lệ (xem đề, mục 2.1)."""
    if not isinstance(measurements, (list, tuple)) or len(measurements) < 3:
        raise ValueError("Cần ít nhất 3 lần đo.")

    copied = list(measurements)
    for n, steps in copied:
        if n <= 0 or steps <= 0:
            raise ValueError("Số bước phải lớn hơn 0.")

    copied.sort(key=lambda item: item[0])

    for i in range(len(copied) - 1):
        prev_n = copied[i][0]
        next_n = copied[i + 1][0]
        if next_n != prev_n * 2:
            raise ValueError("Các lần đo phải có n tăng gấp đôi.")

    return copied


def growth_ratios(measurements):
    """Trả về list tỉ lệ số bước giữa hai lần đo liên tiếp, làm tròn 2 chữ số (xem đề, mục 2.2)."""
    ordered = check_measurements(measurements)
    ratios = []
    for i in range(len(ordered) - 1):
        prev_steps = ordered[i][1]
        next_steps = ordered[i + 1][1]
        ratios.append(round(next_steps / prev_steps, 2))
    return ratios


def classify(measurements):
    """Trả về lớp độ phức tạp theo bảng quy tắc ở mục 2.3 của đề."""
    ordered = check_measurements(measurements)
    ratios = growth_ratios(ordered)

    all_steps = [steps for _, steps in ordered]
    if len(set(all_steps)) == 1:
        return "O(1)"

    if any(r < 1 for r in ratios):
        return "Không xác định"

    avg_r = _average(ratios)
    if avg_r < 1.5:
        return "O(log n)"
    if avg_r < 2.15:
        return "O(n)"
    if avg_r < 3:
        return "O(n log n)"
    if avg_r < 5:
        return "O(n^2)"
    return "Không xác định"


def report_line(name, measurements):
    """Trả về một dòng của bảng hiệu năng (xem đề, mục 2.4)."""
    try:
        ratios = growth_ratios(measurements)
        label = classify(measurements)
        avg_r = _average(ratios)
        return f"{name}: {label} (tỉ lệ trung bình {avg_r:.2f})"
    except ValueError as err:
        return f"{name}: số đo không hợp lệ - {err}"


if __name__ == "__main__":
    reports = {
        "in_tieu_de": [(1000, 4), (2000, 4), (4000, 4), (8000, 4)],
        "tim_don": [(1000, 10), (2000, 11), (4000, 12), (8000, 13)],
        "tong_doanh_thu": [(1000, 1002), (2000, 2002), (4000, 4002), (8000, 8002)],
        "xep_hang": [(1000, 9976), (2000, 21952), (4000, 47904), (8000, 103808)],
        "don_trung": [(4000, 7998000), (1000, 499500), (2000, 1999000)],
        "do_nham": [(1000, 500), (3000, 1500), (9000, 4500)],
        "thieu_so_do": [(1000, 10), (2000, 20)],
        "giam_dan": [(1000, 90), (2000, 60), (4000, 30)],
    }
    for name, data in reports.items():
        print(report_line(name, data))
    print("Tỉ lệ của don_trung:", growth_ratios(reports["don_trung"]))
    print("Số đo don_trung giữ nguyên thứ tự:", reports["don_trung"][0])