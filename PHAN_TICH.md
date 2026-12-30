# Phân tích và thiết kế: lịch suất chiếu CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lịch theo tiêu chí | Tiêu chí `1`, `2`, hoặc `3` (`str`) | Các dòng `<stt>. <mã> \| <giờ> \| P<phòng> \| <phim> \| <ghế> ghế` | Tiêu chí sai: `Lỗi: Tiêu chí phải là 1, 2 hoặc 3`; không sửa `shows` |
| 2. Đặt vé | `code`, `seats_text` (`str`) | `Đã đặt vé suất <MÃ>, còn <n> ghế` | Không có suất: `Lỗi: Không có suất <MÃ>`; Hết vé: `Lỗi: Suất <MÃ> đã hết vé`; Số vé sai: `Lỗi: Số vé phải từ 1 đến <ghế trống>` |
| 3. Xem suất còn vé | Không nhập thêm | Các dòng suất có `seats > 0`, xếp theo tiêu chí `1` | Suất về `0` ghế không xuất hiện trong danh sách |
| 4. Thoát / Menu chính | Lựa chọn (`str`) | `Tạm biệt!` | Menu sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình
1. Khởi tạo `shows = make_shows()` trong `main()`.
2. Vòng lặp menu chính `1-4`:
   - `1`: đọc tiêu chí `1-3`, gọi `sort_shows(shows, criterion)` trong `try...except ValueError`, in bằng `show_rows(rows)`.
   - `2`: đọc mã suất và số vé, gọi `book(shows, code, seats_text)` trong `try...except ValueError`, in `Đã đặt vé suất <mã>, còn <left> ghế`.
   - `3`: gọi `still_open(shows)`, in bằng `show_rows(rows)`.
   - `4`: in `Tạm biệt!` và thoát.
   - Khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`.

## 3. Khóa tuple của ba tiêu chí, chạy tay tiêu chí 2
- Python so sánh hai tuple theo từng phần tử từ trái sang phải (lexicographical comparison) cho tới khi gặp cặp khác nhau.
- Khóa từng tiêu chí:
  - Tiêu chí `"1"`: `(show[2], show[3])` — `(giờ tăng, phòng tăng)`.
  - Tiêu chí `"2"`: `(-show[4], show[2], show[3])` — `(ghế trống giảm, giờ tăng, phòng tăng)`.
  - Tiêu chí `"3"`: `(show[1], show[2])` — `(tên phim tăng, giờ tăng)`.
- Chạy tay tiêu chí `"2"` trên 6 suất mẫu:
  - `S02`: `(-120, "09:15", 1)`
  - `S05`: `(-80, "14:00", 2)`
  - `S03`: `(-42, "09:15", 2)`
  - `S06`: `(-42, "19:30", 1)`
  - `S01`: `(-42, "19:30", 3)`
  - `S04`: `(0, "21:50", 1)`
  - Thứ tự: `S02`, `S05`, `S03`, `S06`, `S01`, `S04`.

## 4. Vì sao reverse=True sai
- `reverse=True` đảo ngược chiều so sánh của  toàn bộ  tuple, không chỉ riêng số ghế trống.
- Ở nhóm cùng `42` ghế (`S03` 09:15 P2, `S06` 19:30 P1, `S01` 19:30 P3), `reverse=True` sẽ đẩy giờ muộn lên trước và phòng lớn lên trước (`S01` 19:30 P3 -> `S06` 19:30 P1 -> `S03` 09:15 P2), vi phạm quy tắc giờ tăng rồi phòng tăng.

## 5. Big-O, sorted và list.sort()
- `sort_shows` với `n` suất: Thời gian  O(n \log n)  (Timsort của `sorted`), bộ nhớ phụ  O(n)  cho list kết quả mới.
- `sorted(iterable, key=...)` tạo và trả về một `list` mới mà không đổi danh sách gốc; `list.sort()` sắp xếp tại chỗ (in-place) và trả về `None` để nhấn mạnh tính đột biến trên chính đối tượng.