# Phân tích và thiết kế: hoạt động mới nhất trước

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `latest_first_v1(events)` | `events`: `list` chứa các sự kiện xếp theo thứ tự từ cũ tới mới (có thể rỗng hoặc chứa phần tử bất kỳ). | Một `list` **mới** chứa toàn bộ phần tử của `events` theo thứ tự mới nhất trước (từ cuối về đầu), không sửa `events`. | - `events = []`: trả về `[]` (list mới, `res is not events`).<br>- `events = ["X"]`: trả về `["X"]` (list mới).<br>- Không làm biến đổi `events` ban đầu. |
| `latest_first_v2(events)` | `events`: `list` chứa các sự kiện xếp theo thứ tự từ cũ tới mới (có thể rỗng hoặc chứa phần tử bất kỳ). | Một `list` **mới** chứa toàn bộ phần tử của `events` theo thứ tự mới nhất trước, không sửa `events`. | - `events = []`: trả về `[]` (list mới, `res is not events`).<br>- `events = ["X"]`: trả về `["X"]` (list mới).<br>- Không làm biến đổi `events` ban đầu. |
| `recent_message(events, k)` | `events`: `list` sự kiện từ cũ tới mới; `k`: `int`, số sự kiện cần hiển thị. | Chuỗi dạng `"<k> hoạt động gần nhất: <ev_m>, <ev_{m-1}>, ..."` với $m = \min(k, \text{len}(events))$. | - `events = []` (khi $k > 0$): `"Chưa có hoạt động nào."`.<br>- `k > len(events)` (khi `events` không rỗng): lấy hết sự kiện, số đếm đúng bằng `len(events)` (`"<n> hoạt động gần nhất: ..."`).<br>- `k <= 0`: `"Số sự kiện cần hiện phải lớn hơn 0."`.<br>- Không sửa `events` (kể cả khi `events` có 200.000 sự kiện). |

## 2. Giải pháp 1

Ý tưởng: Duyệt tuần tự từng sự kiện trong `events` từ đầu tới cuối (từ cũ tới mới) và chèn mỗi phần tử vào đầu (`index = 0`) của danh sách kết quả mới. Mỗi lần chèn vào đầu, các phần tử đã có trong danh sách kết quả phải dịch sang phải một vị trí.

Minh họa trên ví dụ ở mục 1:
- `events = ["Đặt GrabBike", "Thanh toán 25.000đ", "Đánh giá 5 sao", "Đặt GrabFood", "Nhận ưu đãi"]`
- Chèn `"Đặt GrabBike"` vào đầu -> `["Đặt GrabBike"]` (0 tham chiếu dịch)
- Chèn `"Thanh toán 25.000đ"` vào đầu -> `["Thanh toán 25.000đ", "Đặt GrabBike"]` (1 tham chiếu dịch)
- Chèn `"Đánh giá 5 sao"` vào đầu -> `["Đánh giá 5 sao", "Thanh toán 25.000đ", "Đặt GrabBike"]` (2 tham chiếu dịch)
- Chèn `"Đặt GrabFood"` vào đầu -> `["Đặt GrabFood", "Đánh giá 5 sao", "Thanh toán 25.000đ", "Đặt GrabBike"]` (3 tham chiếu dịch)
- Chèn `"Nhận ưu đãi"` vào đầu -> `["Nhận ưu đãi", "Đặt GrabFood", "Đánh giá 5 sao", "Thanh toán 25.000đ", "Đặt GrabBike"]` (4 tham chiếu dịch)

Mã giả:
```text
hàm latest_first_v1(events):
    ket_qua = []
    so_tham_chieu_dich = 0
    với mỗi su_kien trong events:
        so_tham_chieu_dich += độ_dài(ket_qua)
        ket_qua.insert(0, su_kien)
    trả về ket_qua
```

## 3. Giải pháp 2

Ý tưởng: Duyệt chỉ số ngược từ cuối danh sách `events` (`len(events) - 1`) giảm dần về `0` (từ mới nhất tới cũ nhất) và nối từng phần tử vào cuối danh sách kết quả mới bằng `append`. Nhờ luôn thêm vào cuối nên không phải dịch chuyển các phần tử đã thêm trước đó.

Minh họa trên ví dụ ở mục 1:
- `idx = 4` (`"Nhận ưu đãi"`) -> `append` -> `["Nhận ưu đãi"]` (0 tham chiếu dịch)
- `idx = 3` (`"Đặt GrabFood"`) -> `append` -> `["Nhận ưu đãi", "Đặt GrabFood"]` (0 tham chiếu dịch)
- `idx = 2` (`"Đánh giá 5 sao"`) -> `append` -> `["Nhận ưu đãi", "Đặt GrabFood", "Đánh giá 5 sao"]` (0 tham chiếu dịch)
- `idx = 1` (`"Thanh toán 25.000đ"`) -> `append` -> `["Nhận ưu đãi", "Đặt GrabFood", "Đánh giá 5 sao", "Thanh toán 25.000đ"]` (0 tham chiếu dịch)
- `idx = 0` (`"Đặt GrabBike"`) -> `append` -> `["Nhận ưu đãi", "Đặt GrabFood", "Đánh giá 5 sao", "Thanh toán 25.000đ", "Đặt GrabBike"]` (0 tham chiếu dịch)

Mã giả:
```text
hàm latest_first_v2(events):
    ket_qua = []
    so_tham_chieu_dich = 0
    với idx từ độ_dài(events) - 1 giảm dần về 0:
        ket_qua.append(events[idx])
    trả về ket_qua
```

## 4. Đo thời gian và số thao tác

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 | Số thao tác GP2 |
|---|---|---|---|---|
| 25.000 | *(đo bằng `timeit` trên máy)* | *(đo bằng `timeit` trên máy)* | 312.487.500 | 0 |
| 50.000 | *(đo bằng `timeit` trên máy)* | *(đo bằng `timeit` trên máy)* | 1.249.975.000 | 0 |
| 100.000 | *(đo bằng `timeit` trên máy)* | *(đo bằng `timeit` trên máy)* | 4.999.950.000 | 0 |

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | $O(n^2)$ | $O(n)$ |
| Bộ nhớ phụ (Big-O) | $O(n)$ | $O(n)$ |
| Kết quả đo | Tăng theo bậc hai khi $n$ tăng; chậm rõ rệt ở kích thước lớn | Tăng tuyến tính theo $n$; nhanh và ổn định ở kích thước lớn |
| Dễ đọc, dễ bảo trì | Dễ hiểu ý tưởng nhưng kém tối ưu khi mở rộng | Rõ ràng, tường minh theo chỉ số ngược, dễ bảo trì |
| Phù hợp với bối cảnh | Không phù hợp cho tài khoản tới 200.000 sự kiện | Phù hợp với yêu cầu mở màn hình < 1s và trả về toàn bộ list mới |

Giải pháp được chọn và lý do: Chọn **Giải pháp 2 (`latest_first_v2`)** cho `recent_message` vì có độ phức tạp thời gian $O(n)$ và **0** tham chiếu phải dịch (so với $O(n^2)$ và $\frac{n(n-1)}{2}$ lần dịch ở Giải pháp 1), đảm bảo xử lý 200.000 sự kiện trong dưới 1 giây trong khi vẫn trả về danh sách mới đảo ngược đầy đủ và giữ nguyên `events`.

## 6. Chạy tay

Với đầu vào `["A", "B", "C", "D"]`:

| Bước | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Khởi tạo | `ket_qua = []`, dịch bước = `0`, tổng dịch = `0` | `ket_qua = []`, dịch bước = `0`, tổng dịch = `0` |
| Bước 1 | Thêm `"A"` vào index 0 -> `["A"]`, dịch bước = `0`, tổng dịch = `0` | `idx = 3` (`"D"`), `append` -> `["D"]`, dịch bước = `0`, tổng dịch = `0` |
| Bước 2 | Thêm `"B"` vào index 0 -> `["B", "A"]`, dịch bước = `1`, tổng dịch = `1` | `idx = 2` (`"C"`), `append` -> `["D", "C"]`, dịch bước = `0`, tổng dịch = `0` |
| Bước 3 | Thêm `"C"` vào index 0 -> `["C", "B", "A"]`, dịch bước = `2`, tổng dịch = `3` | `idx = 1` (`"B"`), `append` -> `["D", "C", "B"]`, dịch bước = `0`, tổng dịch = `0` |
| Bước 4 | Thêm `"D"` vào index 0 -> `["D", "C", "B", "A"]`, dịch bước = `3`, tổng dịch = `6` | `idx = 0` (`"A"`), `append` -> `["D", "C", "B", "A"]`, dịch bước = `0`, tổng dịch = `0` |

Số tham chiếu phải dịch: giải pháp 1 là **6**, giải pháp 2 là **0**.