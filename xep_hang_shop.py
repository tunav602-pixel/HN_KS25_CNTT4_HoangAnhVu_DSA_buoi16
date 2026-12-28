"""Bảng xếp hạng shop theo điểm đánh giá trên Lazada."""


def normalize(code):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ hoa."""
    return code.strip().upper()


def is_valid_code(code):
    """Có sẵn. Mã shop hợp lệ: SL và đúng 3 chữ số, ví dụ SL101."""
    return len(code) == 5 and code[:2] == "SL" and code[2:].isdigit()


def comes_before(a, b):
    """Trả về True nếu cặp (rating, code) a đứng trước cặp b."""
    rating_a, code_a = a
    rating_b, code_b = b
    if rating_a != rating_b:
        return rating_a > rating_b
    return code_a < code_b


class SellerRanking:
    def __init__(self):
        # Bảng luôn ở trạng thái đã xếp: list các cặp (rating, code)
        self.board = []
        # Dict lưu code -> rating để kiểm tra "shop đã có" và lấy điểm cũ trong O(1)
        self.scores = {}

    def _insert_sorted(self, item):
        """Chèn item vào đúng vị trí theo kiểu 1 lượt Insertion sort (không dùng insert())."""
        self.board.append(item)
        i = len(self.board) - 1
        while i > 0 and comes_before(item, self.board[i - 1]):
            self.board[i] = self.board[i - 1]
            i -= 1
        self.board[i] = item

    def _remove_at(self, idx):
        """Bỏ phần tử tại idx bằng cách dồn trái và pop()."""
        n = len(self.board)
        for i in range(idx, n - 1):
            self.board[i] = self.board[i + 1]
        self.board.pop()

    def add(self, code, rating):
        """Thêm shop mới với điểm rating (0 đến 5); trả về thông báo."""
        code = normalize(code)
        if not is_valid_code(code):
            return f"Mã không hợp lệ: {code}"
        if not (0 <= rating <= 5):
            return f"Điểm không hợp lệ: {rating}"
        if code in self.scores:  # O(1) nhờ dict
            return f"Shop đã có: {code}"

        self.scores[code] = rating
        self._insert_sorted((rating, code))  # O(n)
        return f"Đã thêm {code}: {rating} sao"

    def update(self, code, rating):
        """Đổi điểm của shop đã có, giữ bảng đúng thứ tự; trả về thông báo."""
        code = normalize(code)
        if not (0 <= rating <= 5):
            return f"Điểm không hợp lệ: {rating}"
        if code not in self.scores:  # O(1) nhờ dict
            return f"Không có shop {code}"

        old_rating = self.scores[code]
        self.scores[code] = rating

        # Bỏ bản ghi cũ trước khi chèn lại để không bị trùng lặp: O(n)
        old_item = (old_rating, code)
        for i in range(len(self.board)):
            if self.board[i] == old_item:
                self._remove_at(i)
                break

        self._insert_sorted((rating, code))  # O(n)
        return f"Đã cập nhật {code}: {old_rating} -> {rating} sao"

    def top(self, k):
        """List k dòng đầu bảng dạng "1. SL103 4.9 sao"; k <= 0 trả về []."""
        if k <= 0:
            return []
        limit = min(k, len(self.board))
        return [
            f"{i + 1}. {self.board[i][1]} {self.board[i][0]} sao"
            for i in range(limit)
        ]

    def rank_of(self, code):
        """Thông báo hạng của shop dạng "SL103 đứng thứ 2/4"."""
        code = normalize(code)
        if code not in self.scores:  # O(1) nhờ dict
            return f"Không có shop {code}"

        total = len(self.board)
        for i in range(total):  # O(n)
            if self.board[i][1] == code:
                return f"{code} đứng thứ {i + 1}/{total}"
        return f"Không có shop {code}"


if __name__ == "__main__":
    ranking = SellerRanking()
    for code, rating in (("SL101", 4.6), ("SL102", 4.9), (" sl103 ", 4.6), ("SL1A4", 4.0),
                         ("SL104", 5.3), ("SL101", 3.0), ("SL105", 3.8)):
        print(ranking.add(code, rating))
    print("\n".join(ranking.top(3)))
    print(ranking.update("SL105", 4.95))
    print(ranking.update("SL999", 4.0))
    print(ranking.rank_of("sl103"), "|", ranking.rank_of("SL105"))
    print(ranking.top(0), len(ranking.top(10)))