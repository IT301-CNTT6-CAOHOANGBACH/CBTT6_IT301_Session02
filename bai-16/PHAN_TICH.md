# Phân tích và thiết kế: đối soát đơn hàng

## 1. Input / Output

Hai hàm `same_orders_v1(ours, carrier)` và `same_orders_v2(ours, carrier)` nhận hai `list[str]` mã đơn. Mã được chuẩn hóa bằng `normalize_code` (bỏ khoảng trắng ở hai đầu và chuyển thành chữ hoa); thứ tự không quan trọng nhưng số lần xuất hiện của từng mã phải bằng nhau. Các hàm chỉ đọc list đầu vào và trả về `bool`.

| Hàm | Trường hợp thường | Bẫy 1: khác thứ tự/cách viết | Bẫy 2: số lần xuất hiện khác | Bẫy 3: khác số đơn | Bẫy 4: cả hai rỗng | Bẫy 5: 50.000 đơn |
|---|---|---|---|---|---|---|
| `same_orders_v1` | `True` khi các mã chuẩn hóa và số lần xuất hiện khớp; nếu có mã lệch thì `False` | `True` nếu sau chuẩn hóa cùng số lần | `False` | `False` ngay khi phát hiện độ dài khác | `True` | Không sửa đầu vào; `O(n log n)` |
| `same_orders_v2` | Cùng kết quả nghiệp vụ với v1 | `True` nếu sau chuẩn hóa cùng số lần | `False` khi không còn mã tương ứng để ghép | `False` ngay khi phát hiện độ dài khác | `True` | Không sửa đầu vào; thời gian `O(n^2)` |
| `reconcile_message` | Chuỗi thông báo khớp hoặc mã không khớp | `"Khớp n đơn."` nếu khớp sau chuẩn hóa | `"Lệch: có mã đơn không khớp."` | `"Lệch: số đơn khác nhau (n và m)."` | `"Chưa có đơn để đối soát."` | Chọn v1; không sửa đầu vào và đáp ứng giới hạn 3 giây |

Trong bảng, `n` và `m` là số phần tử lần lượt của `ours` và `carrier`. Trường hợp độ dài khác nhau được kiểm tra trước khi chuẩn hóa/so sánh mã. Nếu danh sách bằng nhau nhưng có mã không khớp, thông báo nêu rõ mã không khớp mà không tiết lộ vị trí hay giá trị mã.

## 2. Giải pháp 1 — Sắp xếp bản sao đã chuẩn hóa

**Ý tưởng:** Tạo hai list mới chứa mã đã chuẩn hóa, sắp xếp chúng rồi so sánh. Sau khi sắp xếp, hai list bằng nhau khi và chỉ khi từng mã xuất hiện cùng số lần; thứ tự ban đầu của hai list không ảnh hưởng.

**Minh họa:** `["DH9001", "DH9002", "DH9003"]` và `[" dh9003", "DH9001 ", "dh9002"]` sau chuẩn hóa rồi sắp xếp đều thành `["DH9001", "DH9002", "DH9003"]`, nên kết quả là `True`.

**Mã giả:**

```text
NẾU độ dài hai list khác nhau: trả về False
tạo list_a là bản sao các mã ours đã chuẩn hóa
tạo list_b là bản sao các mã carrier đã chuẩn hóa
sắp xếp list_a và list_b
trả về (list_a bằng list_b)
```

Độ phức tạp: `O(n log n)` thời gian, `O(n)` bộ nhớ phụ.

## 3. Giải pháp 2 — Tìm và loại mã đã ghép

**Ý tưởng:** Tạo một list mới gồm mã của đơn vị vận chuyển đã chuẩn hóa. Lần lượt chuẩn hóa từng mã của mình, tìm một lần xuất hiện tương ứng trong list mới rồi loại đúng phần tử đó; nếu không tìm được thì hai bên lệch. Việc loại từng lần xuất hiện bảo toàn số lượng mã trùng lặp, không chỉ kiểm tra sự hiện diện.

**Minh họa:** Với hai list đã chuẩn hóa `["DH9001", "DH9002", "DH9003"]` và `["DH9003", "DH9001", "DH9002"]`, lần lượt ghép và loại `DH9001`, `DH9002`, `DH9003`; list còn lại rỗng, nên kết quả là `True`.

**Mã giả:**

```text
NẾU độ dài hai list khác nhau: trả về False
tạo list_chua_ghep là mã carrier đã chuẩn hóa
VỚI mỗi mã trong ours:
    chuẩn hóa mã
    tìm vị trí của một mã bằng nó trong list_chua_ghep
    NẾU không tìm thấy: trả về False
    loại phần tử ở vị trí đó khỏi list_chua_ghep
trả về True
```

Độ phức tạp xấu nhất: `O(n^2)` thời gian do tìm kiếm và loại phần tử trên list; `O(n)` bộ nhớ phụ.

## 4. Đo thời gian bằng `timeit`

Đo mỗi lần gọi một hàm với hai list khớp, khác thứ tự (`carrier` là `ours` đảo ngược). Mỗi cấu hình chạy 3 lần bằng `timeit.repeat(number=1, repeat=3)` và lấy lần nhanh nhất. Đây là thời gian đo trên máy cá nhân, có thể dao động theo tải hệ thống.

| n (mỗi bên) | Giải pháp 1 (giây) | Giải pháp 2 (giây) |
|---:|---:|---:|
| 1.000 | 0,000200 | 0,005251 |
| 2.000 | 0,000381 | 0,019359 |
| 4.000 | 0,000741 | 0,076674 |

**Môi trường đo:** Python 3.12.3; Windows 10 (10.0.19045); máy `DESKTOP-9DK7035`, CPU Intel64 Family 6 Model 140 Stepping 1. Số đo có độ chính xác đến micro giây theo đồng hồ của `timeit`; thời gian thực tế có thể khác giữa các máy.

## 5. So sánh và lựa chọn

| Tiêu chí | Giải pháp 1: sắp xếp | Giải pháp 2: tìm và loại |
|---|---|---|
| Thời gian (Big-O) | `O(n log n)` | Xấu nhất `O(n^2)` |
| Bộ nhớ phụ (Big-O) | `O(n)` cho hai bản sao đã chuẩn hóa | `O(n)` cho list mã carrier còn chưa ghép |
| Kết quả đo | 0,000200 / 0,000381 / 0,000741 giây với n = 1.000 / 2.000 / 4.000 | 0,005251 / 0,019359 / 0,076674 giây với n = 1.000 / 2.000 / 4.000 |
| Dễ đọc, dễ bảo trì | Cách làm ngắn, trực tiếp; thứ tự và số lần xuất hiện được xử lý tự nhiên bởi phép so sánh list đã sắp xếp | Thể hiện rõ việc ghép từng đơn, nhưng cần hiểu thao tác tìm và xóa; dễ tốn thời gian khi danh sách lớn |
| Phù hợp với bối cảnh | Tốt: chạy nhanh với 50.000 đơn, xử lý trùng lặp đúng và không đổi list gốc | Không phù hợp làm lựa chọn chính ở quy mô 50.000 vì thời gian bậc hai |

**Lựa chọn:** `reconcile_message` dùng giải pháp 1 qua `same_orders_v1`. Kết quả đo nhanh hơn giải pháp 2 ở cả ba cỡ thử nghiệm và tăng phù hợp với độ phức tạp `O(n log n)`, nên phù hợp hơn với yêu cầu 50.000 đơn trong 3 giây. Giải pháp này chỉ sắp xếp các list mới đã chuẩn hóa, do đó giữ nguyên thứ tự và cách viết của hai list dùng để lưu trữ.

## 6. Chạy tay trên bẫy 2

Đầu vào:

```text
ours   = ["DH9001", "DH9001", "DH9002"]
carrier = ["DH9001", "DH9002", "DH9002"]
```

| Bước | Giải pháp 1: sắp xếp | Giải pháp 2: tìm và loại |
|---|---|---|
| 1 | Độ dài đều là 3, tiếp tục. | Độ dài đều là 3; tạo `chua_ghep = ["DH9001", "DH9002", "DH9002"]`. |
| 2 | Chuẩn hóa và sắp xếp: `ours = ["DH9001", "DH9001", "DH9002"]`; `carrier = ["DH9001", "DH9002", "DH9002"]`. | Mã `DH9001` thứ nhất tìm thấy ở vị trí 0; loại đi, còn `["DH9002", "DH9002"]`. |
| 3 | So sánh: phần tử đầu bằng nhau; phần tử thứ hai khác (`DH9001` và `DH9002`). Trả về `False`. | Mã `DH9001` thứ hai không có trong list còn lại. Trả về `False`. |
