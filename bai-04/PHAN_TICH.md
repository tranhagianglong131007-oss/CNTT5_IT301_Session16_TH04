# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem thứ tự | Không có | In danh sách theo thứ tự ưu tiên; không sửa list gốc | Hết khách: Không còn khách chờ |
| 2. Check-in | Mã vé, nhóm, ghế (str) | Chuẩn hóa rồi in: Đã check-in VJ1007 | Lỗi mã vé, trùng vé, sai nhóm, sai ghế, trùng ghế (in sau Lỗi:) |
| 3. Mời khách | Số lượng k (str → int) | Xóa k khách đầu, in: Mời lên máy bay: <mã>, ... | Hết khách: Không còn khách chờ; k sai/ngoài 1..n: Lỗi: Số khách phải từ 1 đến n |
| 4. Thoát | 4 (str) | In: Còn n khách chờ. Tạm biệt! rồi dừng | Khác 1-4: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. |

## 2. Luồng chương trình

1. Khởi tạo passengers = make_passengers().
2. Lặp: in menu, đọc choice.
   - 1: gọi boarding_order() trên bản chép và in danh sách (hoặc báo rỗng).
   - 2: nhập vé/nhóm/ghế, gọi check_in() trong try/except ValueError.
   - 3: còn khách thì nhập k, gọi board() trong try/except ValueError.
   - 4: in số khách còn chờ và thoát.
   - Khác: báo lựa chọn không hợp lệ.

## 3. Khóa so sánh ba tiêu chí

Dùng tuple (hạng_nhóm, -hàng_ghế, chữ_ghế):
- hạng_nhóm tăng dần: Hỗ trợ đặc biệt = 0, SkyBoss = 1, Thường = 2.
- -hàng_ghế giảm dần: đổi dấu âm để hàng lớn đứng trước (ví dụ -31 < -12).
- chữ_ghế tăng dần: A đến F (31A đứng trước 31F).

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

Giải thuật: Sao chép passengers sang result. Với i từ 1 đến n-1, lưu phần tử current và khóa key; dịch các phần tử bên trái có khóa lớn hơn key sang phải 1 vị trí, rồi chèn current vào chỗ trống.

```mermaid
flowchart TD
    A["Sao chép passengers -> result"] --> B["i = 1"]
    B --> C{"i < n?"}
    C -- Không --> D["Trả về result"]
    C -- Có --> E["Lưu current, key; j = i - 1"]
    E --> F{"j >= 0 và key[j] > key?"}
    F -- Có --> G["result[j+1] = result[j]; j -= 1"] --> F
    F -- Không --> H["result[j+1] = current; i += 1"] --> C
```

Chạy tay trên 6 khách mẫu (thứ tự ban đầu: VJ1001, VJ1002, VJ1003, VJ1004, VJ1005, VJ1006):

| i | Khách xét (khóa) | Mảng sau khi chèn |
|---|---|---|
| 1 | VJ1002 (1, -2, A) | VJ1002, VJ1001, VJ1003, VJ1004, VJ1005, VJ1006 |
| 2 | VJ1003 (2, -31, F) | VJ1002, VJ1003, VJ1001, VJ1004, VJ1005, VJ1006 |
| 3 | VJ1004 (0, -18, B) | VJ1004, VJ1002, VJ1003, VJ1001, VJ1005, VJ1006 |
| 4 | VJ1005 (2, -31, A) | VJ1004, VJ1002, VJ1005, VJ1003, VJ1001, VJ1006 |
| 5 | VJ1006 (1, -1, C) | VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001 |
