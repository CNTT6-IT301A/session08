"""Lịch sử nghe gần đây: danh sách liên kết đôi, bài vừa nghe nằm ở đầu. Mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI"."""


class Node:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class RecentHistory:
    def __init__(self, limit=4):
        self.head = None      # bài vừa nghe gần nhất
        self.tail = None      # bài nghe lâu nhất
        self.size = 0         # số bài trong lịch sử
        self.limit = limit    # số bài tối đa được giữ

    def record(self, code, title):
        """Ghi nhận một lượt nghe. Trả về thông báo (xem đề, mục 2.1)."""
        code = code.strip().upper()
        title = title.strip()
        value = f"{code} - {title}"

        current = self.head
        while current is not None:
            current_code = current.value.split(" - ", 1)[0]
            if current_code == code:
                if current is self.head:
                    return f"Bài {code} đang ở đầu lịch sử."

                # Gỡ chính node cũ rồi đưa nó lên đầu, không tạo node mới.
                self._detach(current)
                current.value = value
                self._add_first(current)
                return f"Đã đưa lên đầu: {value}"
            current = current.next

        # Bài mới: tạo node và đưa vào đầu trong O(1).
        node = Node(value)
        self._add_first(node)

        removed = None
        if self.limit >= 0 and self.size > self.limit:
            removed = self.tail
            self._detach(removed)

        if removed is not None:
            return f"Đã ghi: {value} (bỏ bài cũ nhất: {removed.value})"
        return f"Đã ghi: {value}"

    def remove_song(self, code):
        """Xóa một bài khỏi lịch sử. Trả về thông báo (xem đề, mục 2.2)."""
        code = code.strip().upper()
        current = self.head
        while current is not None:
            current_code = current.value.split(" - ", 1)[0]
            if current_code == code:
                value = current.value
                self._detach(current)
                return f"Đã xóa khỏi lịch sử: {value}"
            current = current.next
        return f"Không tìm thấy bài {code} trong lịch sử."

    def to_lines(self):
        """Trả về list các dòng, bài vừa nghe gần nhất đứng trước (xem đề, mục 2.3)."""
        if self.head is None:
            return ["Chưa có lịch sử nghe."]

        lines = []
        current = self.head
        position = 1
        while current is not None:
            lines.append(f"{position}. {current.value}")
            position += 1
            current = current.next
        return lines

    def to_lines_oldest_first(self):
        """Trả về list các dòng, bài nghe lâu nhất đứng trước, đi từ tail theo prev (xem đề, mục 2.4)."""
        if self.tail is None:
            return ["Chưa có lịch sử nghe."]

        lines = []
        current = self.tail
        position = 1
        while current is not None:
            lines.append(f"{position}. {current.value}")
            position += 1
            current = current.prev
        return lines

    def _add_first(self, node):
        """Thêm một node đã tồn tại lên đầu và sửa cả hai hướng liên kết."""
        node.prev = None
        node.next = self.head
        if self.head is not None:
            self.head.prev = node
        else:
            self.tail = node
        self.head = node
        self.size += 1

    def _detach(self, node):
        """Gỡ node khỏi một trong bốn vị trí và cập nhật head, tail, size."""
        if node.prev is not None:
            node.prev.next = node.next
        else:
            self.head = node.next

        if node.next is not None:
            node.next.prev = node.prev
        else:
            self.tail = node.prev

        node.prev = None
        node.next = None
        self.size -= 1


if __name__ == "__main__":
    history = RecentHistory(limit=4)
    print(history.record("ZM001", "Bình minh trên phố"))
    print(history.record("  zm002 ", " Mưa đêm "))
    print(history.record("ZM003", "Đường về nhà"))
    print(history.record("zm001", "Bình minh trên phố"))
    print(history.record("ZM001", "Bình minh trên phố"))
    print(history.record("ZM004", "Phố cũ"))
    print(history.record("ZM005", "Gió qua thềm"))
    for line in history.to_lines():
        print(line)
    print("Từ cũ đến mới:")
    for line in history.to_lines_oldest_first():
        print(line)
    print("Số bài trong lịch sử:", history.size)
    print(history.remove_song("ZM999"))
    print(history.remove_song("zm003"))
    print(history.remove_song("ZM005"))
    for line in history.to_lines():
        print(line)
    print("Bài cũ nhất:", history.tail.value)
