# Phân tích lỗi: đếm và tìm bài hát trong danh sách phát

## 1. Chạy tay count() trên danh sách bốn bài


| Vòng lặp | current trước vòng | total sau vòng | current sau vòng |
| ---------- | --------------------- | --------------- | ----------------- |
| 1          | ZM001                 | 1               | ZM002             |
| 2          | ZM002                 | 2               | ZM003             |
| 3          | ZM003                 | 3               | ZM004             |
| 4          | ZM004                 | 4               | None              |

Vòng lặp dừng khi current ở node nào? Node đó đã được đếm chưa?

## 2. Điều kiện đúng của vòng while trong count

điều kiện đúng là: current is not None

## 3. Vì sao empty.count() báo AttributeError? Sau khi sửa còn lỗi không?

khi tạo một danh sách mới rỗng thì self.head là None và gán cho current cũng là None nên khi đến điều kiện của while thì nó cố truy cập vào .next của None nên báo lỗi ngay. Sau khi sửa thì không còn lỗi.

## 4. Trong find, biến nào bị dời đi? Sau find("ZM003"), head trỏ tới node nào?

Biến `self.head` bị dời đi trong mỗi bước của vòng lặp bằng lệnh `self.head = self.head.next`.

Sau `find("ZM003")`, vòng lặp đã trả về tại vị trí 2 nên `head` trỏ tới node `ZM003`.

## 5. Các node ZM001, ZM002 còn trong bộ nhớ không? Còn đi tới được không?

Sau khi `head` di chuyển tới `ZM003`, không còn tham chiếu nào trong danh sách trỏ tới `ZM001` hoặc `ZM002`. Chúng không còn truy cập được từ danh sách và có thể được Python thu hồi bộ nhớ tự động (garbage collection).

Không còn cách đi tới `ZM001` hoặc `ZM002` bằng `head`, `tail` hoặc duyệt theo `next`, vì danh sách liên kết đơn không có con trỏ ngược.

## 6. Vì sao find("ZM999") trả về 2? Khi không tìm thấy phải trả về gì?

Sau lần tìm `ZM003`, `head` đã bị dời tới `ZM003`. `find("ZM999")` bắt đầu lại với `position = 0`, duyệt `ZM003` rồi `ZM004`, rồi biến `head` thành `None`. Sau đó vòng lặp kết thúc và phương thức trả lại `position`, có giá trị `2`, dù danh sách không chứa `ZM999`.

Khi không tìm thấy mã bài, `find` phải trả về `None`.

## 7. Vòng lặp của find viết lại với biến current

```python
position = 0
current = self.head
while current is not None:
    if current.value == code:
        return position
    current = current.next
    position += 1
return None
```

Biến `current` chỉ dùng để duyệt; `head` luôn giữ nguyên nên các thao tác tìm kiếm không làm thay đổi danh sách.

## 8. Big-O thời gian của count và find, kèm lý do

- `count`: $O(n)$ vì phải duyệt qua mọi node để cộng số lượng.
- `find`: trường hợp xấu nhất $O(n)$, chẳng hạn tìm mã không tồn tại hoặc mã nằm ở node cuối.
- Với danh sách rỗng hoặc khi tìm thấy ngay node đầu, số bước ít hơn, tương ứng $O(1)$ trong trường hợp tốt.
