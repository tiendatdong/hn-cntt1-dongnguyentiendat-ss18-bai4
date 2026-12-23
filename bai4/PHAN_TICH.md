# PHÂN TÍCH VÀ THIẾT KẾ – VIETJET BOARDING CLI

## 1. Phân tích Input/Output

| Chức năng  | Input                | Output                                             |
| ---------- | -------------------- | -------------------------------------------------- |
| Xem thứ tự | Danh sách hành khách | Danh sách mới đã sắp xếp                           |
| Check-in   | Mã vé, nhóm, ghế     | Mã vé chuẩn hóa hoặc thông báo lỗi                 |
| Mời khách  | Số lượng k           | Danh sách mã vé được mời và xóa khỏi danh sách chờ |
| Thoát      | Lựa chọn 4           | Số khách còn chờ                                   |

### Các trường hợp kiểm tra

| Trường hợp              | Input           | Kết quả                      |
| ----------------------- | --------------- | ---------------------------- |
| Mã vé hợp lệ            | vj1007          | Chuẩn hóa thành VJ1007       |
| Mã vé sai               | VN1008          | Báo lỗi mã vé                |
| Mã vé trùng             | VJ1002          | Báo hành khách đã check-in   |
| Nhóm viết thường        | thường          | Chuẩn hóa thành Thường       |
| Nhóm không hợp lệ       | VIP             | Báo lỗi nhóm                 |
| Ghế viết thường         | 25d             | Chuẩn hóa thành 25D          |
| Ghế sai                 | 41A, 12G        | Báo lỗi ghế                  |
| Ghế trùng               | 31f             | Báo ghế 31F đã có người      |
| Số khách bằng 0         | 0               | Báo lỗi số khách             |
| Số khách vượt danh sách | 9               | Báo lỗi số khách             |
| Nhập chữ thay số        | x               | Báo lỗi số khách             |
| Danh sách rỗng          | Không còn khách | Hiển thị Không còn khách chờ |

## 2. Thiết kế khóa so sánh

Thứ tự ưu tiên gồm ba tiêu chí:

1. Nhóm hành khách: Hỗ trợ đặc biệt, SkyBoss, Thường.
2. Hàng ghế: số hàng lớn hơn được ưu tiên trước.
3. Chữ ghế: A đến F.

Quy đổi nhóm thành số:

- Hỗ trợ đặc biệt: 0
- SkyBoss: 1
- Thường: 2

Khóa so sánh:

`(group_rank, -row, seat_letter)`

Trong đó:

- `group_rank`: thứ tự ưu tiên nhóm, tăng dần.
- `-row`: đổi dấu số hàng để hàng lớn hơn được xếp trước.
- `seat_letter`: chữ ghế tăng dần theo bảng chữ cái.

Ví dụ:

- 31A đứng trước 31F.
- 31F đứng trước 12C.
- Hỗ trợ đặc biệt luôn đứng trước SkyBoss và Thường.

## 3. Giải thuật Insertion Sort

### Ý tưởng

Insertion Sort chia danh sách thành phần đã sắp xếp và phần chưa sắp xếp.

Ở mỗi bước, lấy một hành khách từ phần chưa sắp xếp, so sánh khóa của người đó với các hành khách phía trước. Dịch các hành khách có khóa lớn hơn sang phải rồi chèn hành khách hiện tại vào vị trí phù hợp.

Thuật toán thực hiện trên bản sao để không thay đổi danh sách check-in ban đầu.

### Các bước thực hiện

1. Sao chép danh sách hành khách.
2. Bắt đầu từ phần tử thứ hai.
3. Tạo khóa so sánh cho hành khách hiện tại.
4. So sánh với các phần tử phía trước.
5. Dịch phần tử có khóa lớn hơn sang phải.
6. Chèn hành khách hiện tại vào vị trí phù hợp.
7. Lặp lại đến hết danh sách.
8. Trả về danh sách mới.

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Sao chép danh sách]
    B --> C[i = 1]
    C --> D{i < n?}
    D -- Không --> K[Trả về danh sách đã sắp xếp]
    D -- Có --> E[Lấy hành khách hiện tại]
    E --> F[Tạo khóa so sánh]
    F --> G[j = i - 1]
    G --> H{j >= 0 và khóa trước lớn hơn?}
    H -- Có --> I[Dịch phần tử sang phải]
    I --> J[j = j - 1]
    J --> H
    H -- Không --> L[Chèn hành khách tại j + 1]
    L --> M[i = i + 1]
    M --> D
    K --> N([Kết thúc])
```

## 4. Chạy tay trên 6 khách mẫu

Danh sách ban đầu:

| Mã vé  | Nhóm            | Ghế |
| ------ | --------------- | --- |
| VJ1001 | Thường          | 12C |
| VJ1002 | SkyBoss         | 2A  |
| VJ1003 | Thường          | 31F |
| VJ1004 | Hỗ trợ đặc biệt | 18B |
| VJ1005 | Thường          | 31A |
| VJ1006 | SkyBoss         | 1C  |

### Các lượt sắp xếp

**Ban đầu:**

`VJ1001, VJ1002, VJ1003, VJ1004, VJ1005, VJ1006`

**Lượt 1:** Chèn VJ1002 (SkyBoss, 2A) trước VJ1001 (Thường, 12C).

`VJ1002, VJ1001, VJ1003, VJ1004, VJ1005, VJ1006`

**Lượt 2:** Chèn VJ1003 (Thường, 31F) trước VJ1001 (Thường, 12C).

`VJ1002, VJ1003, VJ1001, VJ1004, VJ1005, VJ1006`

**Lượt 3:** Chèn VJ1004 (Hỗ trợ đặc biệt, 18B) lên đầu danh sách.

`VJ1004, VJ1002, VJ1003, VJ1001, VJ1005, VJ1006`

**Lượt 4:** Chèn VJ1005 (Thường, 31A) trước VJ1003 (Thường, 31F).

`VJ1004, VJ1002, VJ1005, VJ1003, VJ1001, VJ1006`

**Lượt 5:** Chèn VJ1006 (SkyBoss, 1C) sau VJ1002 (SkyBoss, 2A).

`VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001`

### Kết quả cuối cùng

| Thứ tự | Mã vé  | Nhóm            | Ghế |
| ------ | ------ | --------------- | --- |
| 1      | VJ1004 | Hỗ trợ đặc biệt | 18B |
| 2      | VJ1002 | SkyBoss         | 2A  |
| 3      | VJ1006 | SkyBoss         | 1C  |
| 4      | VJ1005 | Thường          | 31A |
| 5      | VJ1003 | Thường          | 31F |
| 6      | VJ1001 | Thường          | 12C |

## 5. Độ phức tạp

Với n hành khách:

- Trường hợp tốt nhất: O(n), khi danh sách đã gần đúng thứ tự.
- Trường hợp trung bình: O(n²).
- Trường hợp xấu nhất: O(n²).
- Bộ nhớ phụ: O(n), do tạo bản sao danh sách.

Insertion Sort phù hợp vì danh sách hành khách thường gần như đã được sắp xếp và số lượng khách có thể thay đổi liên tục.

## 6. Kết luận

Chương trình sử dụng Insertion Sort để sắp xếp hành khách theo nhóm ưu tiên, hàng ghế giảm dần và chữ ghế tăng dần.

Các thao tác check-in, xem thứ tự và mời khách được tách thành các hàm nghiệp vụ riêng. Chương trình kiểm tra dữ liệu đầu vào, xử lý lỗi và không làm thay đổi danh sách gốc khi chỉ xem thứ tự lên máy bay.
