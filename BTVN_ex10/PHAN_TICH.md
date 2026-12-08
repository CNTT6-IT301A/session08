# Phân tích và thiết kế: lịch sử "Nghe gần đây"

## 1. Input / Output

| Chức năng | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `record(code, title)` | `code: str`, `title: str` | Bài mới: `"Đã ghi: MÃ - TÊN"` | Chuẩn hóa khoảng trắng và mã viết hoa. Nghe lại cũ: `"Đã đưa lên đầu: MÃ - TÊN"`; bài đang ở đầu: `"Bài MÃ đang ở đầu lịch sử."`; vượt limit: `"Đã ghi: MÃ - TÊN (bỏ bài cũ nhất: MÃ_CŨ - TÊN_CŨ)"`. |
| `remove_song(code)` | `code: str` | `"Đã xóa khỏi lịch sử: MÃ - TÊN"` | Chuẩn hóa mã. Không tìm thấy: `"Không tìm thấy bài MÃ trong lịch sử."` |
| `to_lines()` | Không có tham số | `list[str]`, đánh số từ đầu tới cuối, ví dụ `"1. ZM003 - Đường về nhà"` | Lịch sử rỗng: `["Chưa có lịch sử nghe."]` |
| `to_lines_oldest_first()` | Không có tham số | `list[str]`, đánh số từ `tail` theo `prev` tới `head` | Lịch sử rỗng: `["Chưa có lịch sử nghe."]` |

## 2. Giải pháp

Tạo hai phương thức phụ `_detach(node)` và `_add_first(node)` để chỉ viết một lần các thao tác sửa liên kết.

- `_detach(node)` là nơi duy nhất gỡ node khỏi danh sách liên kết đôi: sửa liên kết của node trước/sau, cập nhật `head`/`tail` nếu cần, xóa `prev` và `next` của node, rồi giảm `size`.
- `_add_first(node)` là nơi duy nhất đưa node đã có hoặc node mới lên đầu: đặt `node.prev = None`, nối `node.next` với `head`, cập nhật `head.prev`, cập nhật `tail` khi danh sách rỗng, đặt `head = node`, rồi tăng `size`.

`record` dùng cả hai phương thức khi nghe lại bài cũ. `remove_song` và việc bỏ bài cũ nhất dùng `_detach`; bài mới dùng `_add_first` trực tiếp. Nhờ đó các thao tác không bị lặp lại ở nhiều nhánh.

Hình bốn trường hợp gỡ node:

| Trường hợp | Liên kết phải sửa |
|---|---|
| Node ở đầu | `head = node.next`; `node.next.prev = None`; `node.prev = None`; `node.next = None`; `size -= 1` |
| Node ở giữa | `node.prev.next = node.next`; `node.next.prev = node.prev`; `node.prev = None`; `node.next = None`; `size -= 1` |
| Node ở cuối | `node.prev.next = None`; `tail = node.prev`; `node.prev = None`; `node.next = None`; `size -= 1` |
| Node duy nhất | `head = None`; `tail = None`; `node.prev = None`; `node.next = None`; `size -= 1` |

Dạng liên kết tổng quát:

```text
[node.prev] <-> [node] <-> [node.next]
```

Sau `_detach(node)`, chuỗi hai node kề được nối trực tiếp hoặc `head`/`tail` được cập nhật khi node nằm ở đầu/cuối.

## 3. Mã giả của record (đủ bốn nhánh)

```text
chuẩn hóa code = code.strip().upper()
chuẩn hóa title = title.strip()
value = code + " - " + title
tìm node trong danh sách theo mã

nếu tìm thấy:
    nếu node là head:
        trả "Bài MÃ đang ở đầu lịch sử."
    ngược lại:
        _detach(node)
        cập nhật node.value = value
        _add_first(node)
        trả "Đã đưa lên đầu: MÃ - TÊN"

nếu không tìm thấy:
    tạo node mới
    _add_first(node)

    nếu size > limit:
        removed = tail
        _detach(removed)
        trả "Đã ghi: MÃ - TÊN (bỏ bài cũ nhất: removed.value)"

    trả "Đã ghi: MÃ - TÊN"
```

## 4. Big-O thời gian (n là số bài trong lịch sử)

| Chức năng | Big-O | Lý do |
|---|---|---|
| `record` | `O(n)` trường hợp tệ nhất | Phải duyệt toàn bộ danh sách để tìm mã bài; sau đó gỡ/thêm node và bỏ tail là `O(1)`. |
| `remove_song` | `O(n)` trường hợp tệ nhất | Phải duyệt từ `head` đến bài cần xóa hoặc đến hết danh sách; sau đó `_detach` là `O(1)`. |
| `to_lines()` | `O(n)` | Duyệt đúng một lần từ `head` theo `next` và tạo một dòng cho mỗi node. |
| `to_lines_oldest_first()` | `O(n)` | Duyệt đúng một lần từ `tail` theo `prev` và tạo một dòng cho mỗi node. |

Trong `record`: bước `O(n)` là tìm node theo mã bài bằng duyệt từ `head`. Các bước `O(1)` là chuẩn hóa chuỗi, `_detach(node)`, `_add_first(node)`, cập nhật `size`, và gỡ `tail` khi vượt giới hạn.
