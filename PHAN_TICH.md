## 1. Input và Output

| Chức năng | Input | Output |
|---|---|---|
| Xem tiền điện | Lựa chọn xem | Tiền điện hoặc chi tiết từng bậc |
| Ghi chỉ số mới | Mã khách hàng, chỉ số mới | Số kWh và tiền điện |
| Tổng tiền cả tổ | Danh sách khách hàng | Tổng tiền điện |
| Hộ dùng nhiều nhất | Danh sách khách hàng | Thông tin hộ dùng nhiều điện |
| Thoát | Lựa chọn 5 | Thông báo kết thúc |

Các trường hợp đặc biệt:

- 0 kWh: tiền điện bằng 0, không có bậc sử dụng.
- 50 kWh: chỉ tính bậc 1.
- 51 kWh: có thêm 1 kWh bậc 2.
- Trên 400 kWh: phần vượt tính theo bậc 6.
- Mã không tồn tại: báo lỗi.
- Chỉ số sai hoặc nhỏ hơn chỉ số cũ: báo lỗi, không cập nhật dữ liệu.
- Menu sai: thông báo không hợp lệ.

## 2. Luồng chương trình

1. Tạo danh sách 4 khách hàng mẫu.
2. Hiển thị menu chính.
3. Người dùng chọn chức năng.
4. Gọi hàm tính toán tương ứng.
5. Nếu dữ liệu sai thì thông báo lỗi.
6. Quay lại menu để tiếp tục.
7. Chọn 5 để thoát.

## 3. Phân tích các hàm đệ quy

### Hàm bill(kwh, tiers)

- Cơ sở: kWh bằng 0 hoặc hết bảng giá thì trả về 0.
- Đệ quy: Tính tiền bậc hiện tại, trừ số kWh đã dùng rồi gọi lại với các bậc còn lại.
- Dừng: Mỗi lần bỏ một bậc giá nên cuối cùng hết bảng giá hoặc hết điện tiêu thụ.

Chạy tay `bill(230, TIERS)`:

| Bậc | kWh | Đơn giá | Thành tiền |
|---|---:|---:|---:|
| 1 | 50 | 1.893 | 94.650 |
| 2 | 50 | 1.956 | 97.800 |
| 3 | 100 | 2.271 | 227.100 |
| 4 | 30 | 2.860 | 85.800 |

Tổng: 505.350đ.

### Hàm breakdown(kwh, tiers)

- Cơ sở: kWh bằng 0 hoặc hết bảng giá thì trả về danh sách rỗng.
- Đệ quy: Tính số điện và tiền của bậc hiện tại, sau đó gọi lại với phần điện còn lại.
- Dừng: Số kWh giảm dần về 0 hoặc hết bậc giá.

### Hàm total_bill(customers, tiers)

- Cơ sở: Danh sách khách hàng rỗng thì trả về 0.
- Đệ quy: Tính tiền hộ đầu tiên rồi cộng với tổng tiền các hộ còn lại.
- Dừng: Mỗi lần bỏ một khách hàng nên danh sách ngắn dần đến rỗng.

### Hàm top_user(customers)

- Cơ sở: Danh sách rỗng trả về None, một hộ trả về chính hộ đó.
- Đệ quy: Tìm hộ dùng nhiều nhất ở phần còn lại rồi so sánh với hộ đầu tiên.
- Dừng: Mỗi lần bỏ một hộ nên danh sách ngắn dần.
- Nếu bằng nhau thì chọn hộ đứng trước bằng cách dùng dấu `>=`.

## 4. Độ sâu đệ quy

**Hàm bill:**

Độ sâu phụ thuộc vào số bậc giá, không phụ thuộc trực tiếp vào số kWh. Bảng giá có 6 bậc nên tối đa khoảng 7 lần gọi nếu tính cả trường hợp cơ sở.

**Hàm total_bill:**

Độ sâu phụ thuộc vào số hộ trong danh sách. Có 2.000 hộ thì có khoảng 2.001 lần gọi tính cả trường hợp cơ sở.

Với 2.000 hộ, Python có thể gặp RecursionError do giới hạn độ sâu đệ quy mặc định.

**Hàm top_user:**

Độ sâu cũng phụ thuộc vào số hộ. Danh sách 2.000 hộ có thể vượt giới hạn đệ quy mặc định.
