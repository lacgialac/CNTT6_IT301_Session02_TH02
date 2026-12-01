# Phân tích và thiết kế: bảng doanh số TGDĐ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | Lựa chọn cách xem (str): 1 hoặc 2 | 1: các nhân viên theo thứ tự trong bảng. 2: xếp hạng doanh số giảm dần. Mỗi người một dòng `<stt>. <mã> \| <họ tên> \| <doanh số> triệu` | Doanh số bằng nhau thì giữ thứ tự trong bảng (NV02 trước NV04). Bảng rỗng: `Chưa có nhân viên nào.` Chọn sai: `Lựa chọn không hợp lệ.` |
| 2 (2 thao tác) | Lựa chọn thao tác (str). Thao tác 1: mã và doanh số đơn mới (str, str). Thao tác 2: mã (str) | 1: `Đã cập nhật: <nhân viên sau khi cộng>`. 2: `Đã xóa <mã> - <họ tên>. Còn <n> nhân viên.` Mã không phân biệt hoa thường, bỏ khoảng trắng hai đầu | Mã không có: `Lỗi: Không có nhân viên <MÃ>`. Doanh số 0, -5, 2.5, x hoặc trống: `Lỗi: Doanh số phải là số nguyên dương`. Khi lỗi bảng giữ nguyên. Chọn sai: `Lựa chọn không hợp lệ.` |
| 3 | Không nhập. Đọc bảng | `Cao nhất: <nhân viên>` và `Thấp nhất: <nhân viên>` | Bằng nhau lấy người đứng trước. Bảng rỗng: `Chưa có nhân viên nào.` |
| 4 (2 thống kê) | Lựa chọn thống kê (str). Thống kê 1: ngưỡng KPI (str) | 1: `Đạt KPI <ngưỡng> triệu: <k>/<n> nhân viên.` Doanh số bằng ngưỡng cũng tính là đạt. 2: `Doanh số trung bình: <x,y> triệu.` một chữ số thập phân, dấu phẩy | Ngưỡng 0, âm, thập phân, chữ hoặc trống: `Lỗi: Ngưỡng KPI phải là số nguyên dương`. Bảng rỗng: `Chưa có nhân viên nào.` nên không chia cho 0. Chọn sai: `Lựa chọn không hợp lệ.` |
| Menu chính, menu phụ | Một chuỗi lựa chọn (str) | Menu chính: 1 đến 4 chạy chức năng rồi in lại menu, 5 in `Đã chốt bảng doanh số. Tạm biệt!` và dừng | Menu chính sai (abc, 6, 7, Enter không nhập): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hỏi lại. Menu phụ sai: `Lựa chọn không hợp lệ.` Chương trình không dừng |

## 2. Luồng chương trình

1. Tạo bảng staff bằng make_staff().
2. Lặp mãi:
   1. In menu chính, đọc lựa chọn, bỏ khoảng trắng hai đầu.
   2. Nếu là "5": in `Đã chốt bảng doanh số. Tạm biệt!` rồi thoát vòng lặp.
   3. Nếu là "1", "2", "3" hoặc "4": gọi chức năng tương ứng.
   4. Còn lại: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi quay lại bước 2.1.

Mã giả từng chức năng:

```
xem_bang:
    nếu staff rỗng: in "Chưa có nhân viên nào.", kết thúc
    đọc cách xem
    nếu 1: in staff theo thứ tự bảng
    nếu 2: in ranking(staff)
    còn lại: in "Lựa chọn không hợp lệ."

cap_nhat:
    đọc thao tác
    nếu 1: đọc mã và doanh số, add_sales, in nhân viên sau khi cộng
    nếu 2: đọc mã, remove_staff, in nhân viên đã xóa và số người còn lại
    ValueError: in "Lỗi: <thông báo>", bảng giữ nguyên

cao_nhat_thap_nhat:
    nếu staff rỗng: in "Chưa có nhân viên nào.", kết thúc
    top = bottom = nhân viên đầu tiên
    với mỗi nhân viên:
        nếu doanh số > top: top = nhân viên đó
        nếu doanh số < bottom: bottom = nhân viên đó
    in top và bottom

thong_ke:
    nếu staff rỗng: in "Chưa có nhân viên nào.", kết thúc
    đọc lựa chọn
    nếu 1: đọc ngưỡng, count_kpi, in k/n
    nếu 2: average_sales, in một chữ số thập phân, đổi dấu chấm thành dấu phẩy
```

Các hàm nghiệp vụ trong doanh_so.py không dùng input() và print(). Việc nhập xuất và bắt ValueError nằm trong main.py nên dữ liệu sai không làm chương trình dừng. Các điều kiện so sánh chỉ dùng dấu lớn hơn hoặc nhỏ hơn thật sự, không dùng lớn hơn hoặc bằng, nên khi doanh số bằng nhau thì người đứng trước được giữ lại.

## 3. Xếp hạng: sort() hay sorted()

| | sort() | sorted() |
|---|---|---|
| Thứ tự bảng gốc | Bị đổi vì sắp xếp ngay trên list gọi nó | Giữ nguyên |
| Giá trị trả về | None | List mới đã sắp xếp |
| Bộ nhớ phụ | Gần như không thêm list mới | Thêm một list mới n phần tử, O(n) |
| Bằng nhau | Giữ thứ tự cũ (ổn định) | Giữ thứ tự cũ (ổn định) |

Chọn sorted(), dùng khóa là doanh số và reverse=True. Lý do: bảng gốc dùng để chấm công nên thứ tự không được đổi, mà sort() sẽ xáo trộn bảng này. Cái giá là thêm một list O(n) tham chiếu tới các nhân viên, chấp nhận được vì bảng gốc quan trọng hơn. Cả hai đều ổn định nên doanh số bằng nhau vẫn giữ đúng thứ tự trong bảng, và reverse=True cũng không làm đảo thứ tự những phần tử bằng nhau.

## 4. Cao nhất và thấp nhất trong một lượt

| Cách | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| Một lượt duyệt | O(n): duyệt n nhân viên đúng một lần, mỗi người so sánh với cao nhất và thấp nhất hiện tại | O(1): chỉ giữ hai biến tham chiếu |
| Sắp xếp rồi lấy đầu, cuối | O(n log n) | O(n) nếu dùng sorted() để giữ nguyên bảng gốc |

Với chuỗi cửa hàng hàng trăm nghìn nhân viên, một lượt duyệt chỉ cần cỡ n bước, còn sắp xếp cần cỡ n nhân log n bước và còn phải tạo thêm một bản sao. Việc sắp xếp cũng là thừa vì chỉ cần hai người ở hai đầu chứ không cần cả bảng xếp hạng.
