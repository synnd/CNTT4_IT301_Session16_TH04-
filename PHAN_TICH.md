# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng                | Dữ liệu nhập (kiểu)                | Kết quả in ra khi hợp lệ                                                      | Thông báo trong các bẫy                                                                          |
| -------------------------- | -------------------------------------- | --------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| Xem thứ tự lên máy bay | Không cần nhập                      | Danh sách khách theo thứ tự ưu tiên; nếu rỗng in :Không còn khách chờ | Không có                                                                                           |
| Check-in                   | Mã vé (str), nhóm (str), ghế (str) | `Đã check-in`                                                                 | Mã vé sai định dạng/trùng, nhóm không hợp lệ, ghế sai định dạng hoặc đã có người |
| Mời khách                | Số khách k (str)                     | `Mời lên máy bay:`                                                           | Số khách phải từ 1 đến <n></n>n                                                                |
| Thoát                     | Lựa chọn `"4"`                     | `Đã thoát chương trình.`                                                  | Không                                                                                               |

## 2. Luồng chương trình



- Khởi tạo danh sách 6 hành khách bằng make_passengers().
- Hiển thị menu chính, sử dụng match case xử lý:
  - Case 1 – Xem thứ tự: Gọi boarding_order() để sắp xếp bản sao bằng Insertion Sort, in danh sách kết quả. Danh sách gốc không thay đổi.
  - Case 2 – Check-in: Nhập mã vé, nhóm, ghế. Kiểm tra dữ liệu, không trùng mã và ghế. Hợp lệ thì chuẩn hóa và thêm khách vào danh sách.
  - Case 3 – Mời khách: Nhập số lượng k, kiểm tra hợp lệ, sắp xếp danh sách, lấy k khách đầu và xóa họ khỏi danh sách chờ.
  - Case 4 – Thoát: Kết thúc chương trình.
  - Case mặc định: Thông báo lựa chọn không hợp lệ.
- Lặp lại menu chính cho đến khi người dùng chọn thoát.

## 3. Khóa so sánh ba tiêu chí



Sử dụng tuple gồm 3 khóa:
(rank, -row, letter)

Tiêu chí	Giá trị khóa	Thứ tự sắp xếp
Nhóm	rank	Hỗ trợ đặc biệt (0) → SkyBoss (1) → Thường (2)
Hàng ghế	-row	Hàng lớn trước (40 → 1)
Chữ ghế	letter	A → B → C → D → E → F
Ví dụ:

- Hỗ trợ đặc biệt luôn lên trước SkyBoss và Thường.
- Cùng nhóm: ghế 31F lên trước ghế 12C.
- Cùng hàng: ghế 31A lên trước ghế 31F.
  Dùng -row để chuyển yêu cầu hàng ghế giảm dần thành thứ tự tăng dần khi so sánh tuple.

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay
