# Phân tích và thiết kế: công cụ tra cứu cho chăm sóc khách hàng

Quy ước: `n` là số đơn trong `orders`, `k` là số kết quả được trả về. Các hàm chỉ đọc dữ liệu; không thay đổi list đơn. So sánh văn bản không phân biệt hoa thường dùng `casefold()`.

## 1. Input / Output

| Hàm | Đầu vào | Kết quả thông thường | Trường hợp không có kết quả / bẫy |
|---|---|---|---|
| `find_order(orders, code)` | List dict có khóa `code`; mã cần tìm | `(vị_trí_từ_1, số_đơn_đã_xét)`; dừng ngay khi thấy mã | Không có: `(None, n)`. List rỗng: `(None, 0)`. |
| `count_status(orders, status)` | List dict có khóa `status`; trạng thái cần đếm | Số đơn có trạng thái trùng, không phân biệt hoa thường | Không có trạng thái trùng hoặc list rỗng: `0`. |
| `orders_of(orders, buyer)` | List dict có khóa `buyer`, `code`; mã khách | List mã đơn của khách, giữ nguyên thứ tự trong dữ liệu | Khách không có đơn hoặc list rỗng: `[]`. |
| `duplicate_codes(orders)` | List dict có khóa `code` | List mã xuất hiện ít nhất hai lần, mỗi mã một lần và tăng dần | Không có mã trùng hoặc list rỗng: `[]`; mã xuất hiện ba lần vẫn chỉ được ghi một lần. |
| `handle(orders, line)` | List đơn và một dòng lệnh | Chuẩn hóa tên lệnh; gọi hàm tương ứng và trả lời bằng một dòng | Dòng trắng báo `Chưa nhập lệnh.`; thiếu tham số báo cú pháp; lệnh lạ báo `Lệnh không hợp lệ`. |

`handle` chấp nhận lệnh không phân biệt hoa thường và khoảng trắng thừa. `TIM` đổi mã đơn thành chữ hoa; `KHACH` đổi mã khách thành chữ thường; `DEM` ghép phần còn lại thành trạng thái với một dấu cách giữa các từ. Các câu trả lời không tìm thấy lần lượt là `Không tìm thấy ...`, `Khách ... chưa có đơn.` và `Không có mã đơn trùng.`.

## 2. Cách làm và trường hợp tốt nhất / xấu nhất

- **`find_order`**: duyệt tuần tự từ đầu list, tăng bộ đếm sau mỗi đơn và dừng khi gặp mã cần tìm. Trường hợp tốt nhất là mã ở vị trí đầu, `O(1)`; xấu nhất là mã ở cuối hoặc không có mã, `O(n)`. Trả về cả vị trí và số đơn đã xét.
- **`count_status`**: duyệt toàn bộ list, so sánh hai trạng thái sau `casefold()` và cộng bộ đếm khi trùng. Luôn xét đủ `n` đơn nên tốt nhất và xấu nhất đều `O(n)`.
- **`orders_of`**: duyệt toàn bộ list và thêm mã đơn vào kết quả nếu mã khách khớp sau `casefold()`. Luôn xét đủ `n` đơn nên thời gian tốt nhất và xấu nhất đều `O(n)`. Kết quả giữ đúng thứ tự ban đầu.
- **`duplicate_codes`**: tạo một list mã riêng, sắp xếp list đó, rồi quét các mã liền kề bằng biến `previous_code` và `run_length`. Khi mã đổi thì đặt lại độ dài dãy bằng 1; nếu cùng mã lặp lại lần đầu (`run_length == 1`) thì thêm mã vào kết quả. Những lần lặp tiếp theo không thêm nữa, bảo đảm mỗi mã chỉ xuất hiện một lần. Sắp xếp có thời gian tốt nhất `O(n)` khi dữ liệu đã có thứ tự thuận lợi cho Timsort và xấu nhất `O(n log n)`; lượt quét sau đó là `O(n)`.
- **`handle`**: tách dòng bằng `split()`, kiểm tra lệnh và tham số, rồi gọi hàm tra cứu. Lệnh `TIM` có thể dừng sớm; các lệnh đếm, lọc và tìm mã trùng duyệt hết dữ liệu. `TRUNG` chi phối bởi `duplicate_codes`.

## 3. `duplicate_codes`: so sánh hai cách và mã giả

**So từng cặp:** so sánh mã của mọi cặp đơn, mất `n(n-1)/2` phép so sánh, tức `O(n²)`. Với 200.000 đơn có gần 20 tỷ cặp; cách này không phù hợp giới hạn 3 giây.

**Sắp xếp bản sao:** sao chép mã đơn ra list mới rồi sắp xếp `O(n log n)`, cuối cùng quét `O(n)`. Cách này đáp ứng giới hạn tốt hơn và chỉ cần bộ nhớ phụ `O(n)`. Vì sắp xếp bản sao, list đơn gốc không bị thay đổi. Khi quét, chỉ thêm mã lúc `run_length == 1`; do đó mã có thể xuất hiện nhiều hơn hai lần nhưng kết quả chỉ chứa nó một lần.

Mã giả:

```text
mã_sắp_xếp = sắp_xếp(một list mới chứa mã của từng đơn)
kết_quả = []
mã_trước = không_có
độ_dài_dãy = 0

cho mỗi mã trong mã_sắp_xếp:
    nếu mã khác mã_trước:
        mã_trước = mã
        độ_dài_dãy = 1
    ngược lại:
        nếu độ_dài_dãy == 1:
            thêm mã vào kết_quả
        tăng độ_dài_dãy lên 1

trả về kết_quả
```

## 4. Độ phức tạp

Bộ nhớ phụ trong bảng không tính list kết quả trả về. Với `duplicate_codes`, list bản sao các mã cần `O(n)`; list kết quả có thể chứa tối đa `O(n)` mã. Với `orders_of`, list kết quả cần `O(k)`.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---:|---:|
| `find_order` | Tốt nhất `O(1)`, xấu nhất `O(n)` | `O(1)` |
| `count_status` | `O(n)` | `O(1)` |
| `orders_of` | `O(n)` | `O(1)` ngoài kết quả (`O(k)`) |
| `duplicate_codes` | Xấu nhất `O(n log n)`; tốt nhất `O(n)` nếu list mã đã gần/đúng thứ tự | `O(n)` |

## Nghiên cứu mở rộng

### `dict`, bảng băm và `Counter`

`dict` lưu các cặp khóa-giá trị và dùng giá trị băm của khóa để tìm vị trí cần tra, thay vì lần lượt so sánh khóa với mọi phần tử như tìm kiếm tuyến tính trên list. Vì thế tra một khóa thường có thời gian trung bình gần `O(1)`. Nếu nhiều khóa va chạm hoặc dữ liệu băm bất lợi, việc tra cứu có thể chậm hơn; không nên hiểu `O(1)` là bảo đảm tuyệt đối trong mọi trường hợp. Khóa dùng trong dict phải hashable.

`collections.Counter` là lớp chuyên đếm các đối tượng hashable; có thể truyền vào một iterable mã đơn để lấy số lần xuất hiện của từng mã. Phần tạo bộ đếm có thời gian trung bình `O(n)`. Để lấy các mã có số đếm lớn hơn một và bảo đảm kết quả tăng dần, phải lọc các khóa trùng rồi gọi `sorted()`; bước sắp xếp cần tối đa `O(u log u)` với `u` là số mã khác nhau. `Counter` không tự trả các khóa theo thứ tự tăng dần.

### Đo bằng `timeit`

Đã chạy `python nghien_cuu.py` trên Python 3.12.3, Windows 10, với 200.000 đơn và 5 lần đo (mỗi lần gọi hàm một lần). Tập dữ liệu có 150.000 mã khác nhau và 50.000 mã bị lặp.

| Cách làm | 5 lần đo (giây) | Nhanh nhất (giây) |
|---|---|---:|
| Sắp xếp bản sao | 0.027927, 0.034661, 0.032330, 0.034720, 0.046319 | 0.027927 |
| `Counter` rồi sắp xếp | 0.078361, 0.043987, 0.041373, 0.044247, 0.038531 | 0.038531 |

Trong lần đo này, cách sắp xếp bản sao nhanh hơn. Đây là kết quả của một máy và một bộ dữ liệu cụ thể, không phải kết luận rằng sắp xếp luôn nhanh hơn `Counter`; `timeit` có thể cho kết quả khác trên máy hoặc dữ liệu khác. Hai cách cho cùng 50.000 mã trùng theo thứ tự tăng dần. Với `Counter`, phải sắp xếp danh sách kết quả để đảm bảo thứ tự này.

### Nguồn đã đọc

1. Python Software Foundation, [Built-in Types — Mapping Types: `dict`](https://docs.python.org/3/library/stdtypes.html#mapping-types-dict).
2. Python Software Foundation, [`collections.Counter`](https://docs.python.org/3/library/collections.html#collections.Counter).
3. Python Software Foundation, [`timeit`](https://docs.python.org/3/library/timeit.html).
