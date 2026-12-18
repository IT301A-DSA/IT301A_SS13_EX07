# Phân tích lỗi: gom chuyến theo quận

## 1. Chạy tay mã lỗi

`dict.fromkeys` cho mọi khóa cùng trỏ tới list L. Sau mỗi chuyến thuộc quận theo dõi, L được nối thêm; chuyến ngoài danh sách lại gán mới vào khóa Khác nên ghi đè chuyến trước.

| Chuyến | groups trong mã cũ (các quận theo dõi cùng chia sẻ L) |
|---|---|
| CX101 Ba Đình | Ba Đình/Cầu Giấy/Hai Bà Trưng: [CX101] |
| CX102 Cầu Giấy | mọi quận theo dõi: [CX101,CX102] |
| CX103 Ba Đình | mọi quận theo dõi: [CX101,CX102,CX103] |
| CX104 Long Biên | Khác: [CX104] |
| CX105 Cầu Giấy | mọi quận theo dõi: [CX101,CX102,CX103,CX105] |
| CX106 Ba Đình | mọi quận theo dõi: [CX101,CX102,CX103,CX105,CX106] |
| CX107 Gia Lâm | Khác: [CX107] |

Có 2 list object ở cuối: list L dùng chung cho ba quận và list mới của Khác. `id(groups[d])` giống nhau với ba quận theo dõi.

## 2. Vì sao các quận dùng chung list

`dict.fromkeys(keys, value)` dùng cùng một đối tượng value cho mọi key. Khởi tạo đúng: `{district: [] for district in districts}` tạo list mới ở mỗi vòng.

## 3. Lỗi của khóa Khác

Dòng `groups["Khác"] = [code]` ghi đè giá trị mỗi lần. Dùng `groups.setdefault("Khác", []).append(code)`. Cả membership của dict và setdefault đều O(1) trung bình; `district in groups` tra khóa dict, O(1) trung bình, không cần dò list districts O(k).

## 4. max(groups, key=len) so sánh gì

Nó lấy khóa quận rồi tính `len` của tên quận. Bản sửa duyệt cặp (quận, danh sách chuyến), so độ dài danh sách. Với quy tắc `>` khi hòa giữ quận đứng trước. Dùng `>=` sẽ thay quận tốt nhất ở mỗi lần hòa nên chọn quận bằng cuối cùng.

## 5. Độ phức tạp

Với n chuyến, k quận theo dõi: khởi tạo O(k), gom O(n) trung bình, tổng O(n+k); bộ nhớ O(n+k). Dict duy trì thứ tự chèn nên quận theo dõi giữ thứ tự đầu vào, Khác được thêm khi cần nên luôn cuối.

## 6. Thứ tự khóa

Ba quận theo dõi lần lượt Ba Đình, Cầu Giấy, Hai Bà Trưng; Khác chỉ được thêm khi chuyến ngoài danh sách đầu tiên xuất hiện nên đứng cuối.

## 7. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Không chuyến, districts A,B | A:[], B:[] | Đúng |
| Hai chuyến ngoài districts [A] | A:[], Khác:[x,y] | Đúng |
| districts rỗng, một chuyến | Khác:[x] | Đúng |
| A và B mỗi quận một chuyến | chọn A (đứng trước) | Đúng |
| tên quận dài nhất nhưng rỗng; quận ngắn có 2 chuyến | chọn quận ngắn | Đúng |
