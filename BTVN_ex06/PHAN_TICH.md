# Phân tích lỗi: tính năng "Phát ngay"

## 1. Vì sao số bài thành 5 sau lần gọi đầu? Thiếu dòng lệnh nào?

Sau khi gỡ `ZM003`, hàm gọi `playlist.add_first(code)`. Hàm `add_first` tạo một node mới và làm `size += 1`. Tuy nhiên chương trình chưa giảm `size` khi gỡ node cũ, nên một lần gỡ rồi thêm lại lại làm `size` tăng lên thay vì giữ nguyên. Cần thêm `playlist.size -= 1` sau khi gỡ thành công, trước hoặc sau `add_first`.

## 2. Lần gọi thứ hai: tail trỏ tới node nào sau khi gỡ? Lệnh cần thêm

Khi gỡ `ZM004` ở cuối, `prev` trỏ tới `ZM003`, còn node `ZM004` vẫn chưa được bỏ khỏi danh sách cũ. Sau lệnh `prev.next = prev.next.next`, giá trị `tail` vẫn đang trỏ tới chính node `ZM004`.

Vì vậy cần cập nhật `tail = prev` ngay sau khi xác định node cuối:

```python
if target is playlist.tail:
    playlist.tail = prev
```

## 3. Lần gọi thứ ba: vì sao có hai bài ZM004?

Vòng `while` bắt đầu từ `prev = playlist.head` và chỉ xét `prev.next`, nên không bao giờ kiểm tra chính `head`. Vì `ZM004` đang ở đầu, vòng lặp không gỡ node này, rồi `add_first("ZM004")` vẫn thêm một node mới `ZM004` vào đầu. Kết quả là xuất hiện hai node `ZM004`.

## 4. Lần gọi với ZM999: vì sao bài vẫn được thêm và hàm trả True?

Vòng `while` duyệt tới cuối nhưng không tìm thấy `ZM999`. Sau vòng lặp, hàm không có câu lệnh dừng hoặc trả `False`, mà vẫn gọi `add_first("ZM999")` và `return True`. Do đó bài không tồn tại bị thêm vào như một bài mới.

## 5. Vì sao ZM005 không xuất hiện?

Ở lần thứ hai, `tail` không được cập nhật sau khi gỡ `ZM004` ở cuối, nên `tail` vẫn trỏ sai tới node `ZM004` cũ. Khi `add_last("ZM005")` chạy, nó nối `ZM005` vào node mà `tail` sai đang trỏ, không phải cuối chuỗi đang duyệt từ `head`. Hơn nữa các lần tìm/lỗi tiếp theo còn làm `head` bị hư hoặc trộn danh sách, vì vậy `ZM005` không xuất hiện ở chuỗi đúng.

## 6. Vì sao danh sách rỗng báo AttributeError?

Trong danh sách rỗng, `playlist.head` là `None`. Code legacy thực hiện `prev = playlist.head` rồi truy cập `prev.next`, nên Python gặp `NoneType` và ném `AttributeError`. `play_now` phải kiểm tra `head is None` trước khi duyệt.

## 7. Các trường hợp play_now phải kiểm tra và giá trị trả về

| Trường hợp | Việc cần làm | Trả về |
|---|---|---|
| Danh sách rỗng | Kiểm tra `head is None`, không thay đổi danh sách | `False` |
| Bài đã ở đầu | Kiểm tra `head.value == code`, không gỡ/thêm lại | `True` |
| Bài ở giữa | Nối `prev.next` sang `target.next`, giảm `size`, thêm bài lên đầu | `True` |
| Bài ở cuối | Nối node đứng trước sang `None`, cập nhật `tail`, giảm `size`, thêm lên đầu | `True` |
| Không có bài | Dừng việc duyệt, không gỡ cũng không thêm | `False` |

## 8. Big-O thời gian của play_now và lý do

Big-O thời gian của `play_now` là `O(n)` trong trường hợp tệ nhất, với `n` là số bài trong danh sách.

Lý do là hàm có thể phải duyệt liên tiếp từ `head` để tìm mã bài ở cuối danh sách hoặc tìm bài không tồn tại. Các thao tác gỡ node, cập nhật `tail`, và `add_first` chỉ sửa vài liên kết/node và `size`, nên chạy trong `O(1)`.
