# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
|1 |Không |Hiển thị danh sách đã được lên lộ trình |Không |
|2 |Int, Str |Đã chèn vào vị trí ...|vị trí phải là số nguyên, vị trí phải từ 1 đến len() + 1, tên phải từ 1 đến 40 ký tự|
|3|Int|Đã xóa "tên", dịch <pos> điểm|Vị trí phải là số nguyên, vị trí phải từ 1 đến len()|
|4|Str, Int|Đã đạo ngược, đã xoay x lần đổi chỗ|Lựa chọn không hợp lệ, vị trí phải là số nguyên, vị trí phải từ 1 đến len()|
|5|Không|"Chúc tài xế giao hàng thuận lợi"|Lựa chọn không hợp lệ|

## 2. Luồng chương trình
## 2. Luồng chương trình

## 2. Luồng chương trình

1. Khởi tạo lộ trình route = make_route() gồm các điểm dừng mẫu
2. Lặp vô hạn (while True):
   - In menu chính (1 đến 5) và đọc lựa chọn choice
   - Nếu choice == "1": Gọi print_route(route) để in lộ trình theo định dạng 1. A -> 2. B -> ...; nếu rỗng thì in "Lộ trình đang trống"
   - Nếu choice == "2": Đọc vị trí bằng read_pos(...) và tên điểm dừng -> gọi insert_stop(route, pos, name). Nếu hợp lệ thì in "Đã chèn vào vị trí pos (dịch shifts điểm)"; nếu lỗi thì bắt ValueError và in "Lỗi: thông báo"
   - Nếu choice == "3": Đọc vị trí bằng read_pos(...) -> gọi remove_stop(route, pos). Nếu hợp lệ thì in "Đã xóa tên (dịch shifts điểm)."; nếu lỗi thì bắt ValueError và in "Lỗi: thông báo"
   - Nếu choice == "4": In menu phụ (1, 2) và đọc lựa chọn sub:
     - "1" -> gọi reverse_route(route) (hai con trỏ left, right đảo ngược tại chỗ) -> in "Đã đảo ngược, và số lần đảo ngược"
     - "2" -> đọc k bằng read_pos(...) -> gọi rotate_route(route, k) (xoay 3 lần đảo tại chỗ) -> in "Đã xoay (swaps lần đổi chỗ)"
     - Khác -> in "Lựa chọn không hợp lệ"
   - Nếu choice == "5": In "Chúc tài xế giao hàng thuận lợi!" và thoát vòng lặp
   - Nếu khác 1-5: In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5"

## 3. Số điểm phải dịch

| Thao tác | Vị trí 1 | Giữa | Cuối | Big-O |
|---|---|---|---|---|
| Chèn |n điểm |n - index |0 điểm |O(n) |
| Xóa |n - 1 |n-1-index |0 điểm |O(n) |

## 4. Xoay bằng ba lần đảo

| Bước | Lộ trình sau bước |
|---|---|
| Đảo đoạn đầu | Chợ Bến Thành, Kho Quận 1, Nhà thờ Đức Bà, Landmark 81, Thảo Điền |
| Đảo đoạn sau | Chợ Bến Thành, Kho Quận 1, Thảo Điền, Landmark 81, Nhà thờ Đức Bà |
| Đảo cả list | Nhà thờ Đức Bà, Landmark 81, Thảo Điền, Kho Quận 1, Chợ Bến Thành |

Số lần đổi chỗ, bộ nhớ phụ: 4 lần đổi chỗ ở ví dụ 5 điểm xoay từ vị trí 3 , bộ nhớ phụ O(1)
