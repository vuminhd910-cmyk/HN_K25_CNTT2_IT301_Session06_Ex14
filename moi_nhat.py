### `moi_nhat.py`


"""Màn hình "Hoạt động gần đây" của ứng dụng Grab: sự kiện mới nhất hiện trước."""


def latest_first_v1(events):
    """List MỚI các sự kiện theo thứ tự mới nhất trước (events xếp từ cũ tới mới); không sửa events.

    Ý tưởng: Duyệt từ cũ tới mới và chèn từng phần tử vào đầu (index 0) list mới.
    Độ phức tạp: Thời gian O(n^2), bộ nhớ phụ O(n).
    """
    reversed_events = []
    shifted_refs = 0

    for event in events:
        shifted_refs += len(reversed_events)
        reversed_events.insert(0, event)

    return reversed_events


def latest_first_v2(events):
    """Cùng kết quả với latest_first_v1, cài theo giải pháp thứ hai.

    Ý tưởng: Duyệt chỉ số ngược từ cuối về đầu và nối từng phần tử vào cuối list mới bằng append.
    Độ phức tạp: Thời gian O(n), bộ nhớ phụ O(n).
    """
    reversed_events = []
    shifted_refs = 0

    for idx in range(len(events) - 1, -1, -1):
        reversed_events.append(events[idx])

    return reversed_events


def recent_message(events, k):
    """Dòng hiển thị k sự kiện mới nhất, dùng giải pháp đã chọn.

    Ý tưởng: Kiểm tra k > 0, đảo toàn bộ events bằng latest_first_v2 (O(n), không sửa events),
    rồi cắt tối đa k phần tử đầu để định dạng thông báo.
    Độ phức tạp: Thời gian O(n), bộ nhớ phụ O(n).
    """
    if k <= 0:
        return "Số sự kiện cần hiện phải lớn hơn 0."

    ordered_events = latest_first_v2(events)
    if not ordered_events:
        return "Chưa có hoạt động nào."

    shown_events = ordered_events[:k]
    return f"{len(shown_events)} hoạt động gần nhất: {', '.join(str(item) for item in shown_events)}"


if __name__ == "__main__":
    events = ["Đặt GrabBike", "Thanh toán 25.000đ", "Đánh giá 5 sao", "Đặt GrabFood", "Nhận ưu đãi"]
    print(latest_first_v2(events))
    print(recent_message(events, 3))
    print(recent_message(events, 10))
    print(recent_message([], 3))
    print(recent_message(events, 0))
    log = [f"SK{k}" for k in range(200000)]
    print(recent_message(log, 2), "| nhật ký gốc giữ nguyên:", log[0])
