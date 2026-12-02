# PHÂN TÍCH VÀ THIẾT KẾ — VIETJET CHECK-IN CLI

## 1. Dữ liệu

`make_passengers()` trả về bản sao mới của danh sách 6 hành khách mẫu, sắp tăng theo mã đặt chỗ:

| Mã | Họ tên | Hành lý |
|---|---|---:|
| AB123 | Nguyễn Minh An | 15 |
| BK207 | Trần Thu Bình | 23 |
| CK310 | Lê Hoàng Cường | 7 |
| DN452 | Phạm Ngọc Dung | 20 |
| HV518 | Hoàng Văn Hải | 18 |
| QT609 | Quách Thị Thu | 25 |

Mỗi hành khách là list con: `[mã đặt chỗ, họ tên, hành lý ký gửi (kg)]`.

---

## 2. Input / Output từng chức năng

### Chức năng 1 — Xem danh sách

- Input: lựa chọn menu phụ `1/2/3`; nếu chọn `2` hoặc `3` thì nhập thêm `k`.
- Output:
  - `1`: in toàn bộ hành khách, mỗi dòng dạng `i. MÃ | Họ tên | X kg`, sau đó in `Tổng: <n> hành khách`.
  - `2`: in `k` người đầu; nếu `k > n` thì in tất cả.
  - `3`: in `k` người cuối; nếu `k > n` thì in tất cả.
- Bẫy:
  - `k` không phải số nguyên dương: in `Lỗi: Số hành khách phải là số nguyên dương`.
  - Menu phụ sai: in `Lựa chọn không hợp lệ.`

### Chức năng 2 — Check-in hành khách

- Input: mã đặt chỗ, họ tên, hành lý.
- Output thành công: `Đã check-in <mã> ở vị trí <i>/<n>.`
- Danh sách được chèn tại đúng vị trí để vẫn tăng theo mã.
- Bẫy:
  - Mã sai định dạng: `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số`.
  - Mã đã tồn tại: `Lỗi: Mã đặt chỗ đã check-in`.
  - Họ tên trống: `Lỗi: Họ tên không được để trống`.
  - Hành lý không phải số nguyên `0..40`: `Lỗi: Hành lý phải là số nguyên từ 0 đến 40`.
  - Khi lỗi, danh sách giữ nguyên.
- Chèn hai đầu:
  - Mã nhỏ hơn mọi mã: chèn vào vị trí 1.
  - Mã lớn hơn mọi mã: chèn vào cuối danh sách.

### Chức năng 3 — Tra cứu mã đặt chỗ

- Input: cách tìm `1/2`, mã cần tìm.
- Output:
  - Tìm thấy: `Tìm tuần tự: ...` hoặc `Tìm có dừng sớm: ...`, kèm `(so sánh <x> mã).`
  - Không thấy: `Tìm tuần tự: không có <mã> (so sánh <x> mã).` hoặc `Tìm có dừng sớm: không có <mã> (so sánh <x> mã).`
- Bẫy:
  - Mã sai định dạng: in lỗi mã đặt chỗ, không so sánh.
  - Menu phụ sai: `Lựa chọn không hợp lệ.`

### Chức năng 4 — Thống kê hành lý

- Input: danh sách hành khách.
- Output: tổng kg hành lý và số hành khách có hành lý `> 20 kg`.
- Chỉ dùng hai biến tích luỹ `total`, `over_20`; không tạo list phụ.

### Chức năng 5 — Thoát

- In: `Đóng quầy check-in. Chúc chuyến bay tốt đẹp!`
- Kết thúc chương trình.

---

## 3. Luồng chương trình

```text
Khởi tạo passengers = make_passengers()
Lặp:
    In menu chính
    Nhập lựa chọn
    Nếu 1: xử lý xem danh sách
    Nếu 2: xử lý check-in
    Nếu 3: xử lý tra cứu
    Nếu 4: xử lý thống kê hành lý
    Nếu 5: in lời tạm biệt, thoát
    Ngược lại: in lỗi menu chính