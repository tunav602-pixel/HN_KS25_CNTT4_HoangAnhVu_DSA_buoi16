
# Phân tích và thiết kế: bảng xếp hạng shop

## 1. Input / Output

| Phương thức | Đầu vào (kiểu dữ liệu)           | Trả về khi hợp lệ                                                                   | Trả về trong các bẫy                                                                                                                                                                                                                                                                                                                                                                                                                 |
| -------------- | -------------------------------------- | --------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `add`        | `code: str`, `rating: float \| int` | `"Đã thêm {code}: {rating} sao"` (chuỗi `str`)                                  | - **Bẫy 1 (mã sai/khác kiểu):** chuẩn hóa trước; nếu sai định dạng trả về `"Mã không hợp lệ: {code}"` (`" sl103 "` được chuẩn hóa thành `"SL103"` và xử lý bình thường).- **Bẫy 3 (điểm ngoài [0, 5]):** `"Điểm không hợp lệ: {rating}"`.- **Trùng mã:** `"Shop đã có: {code}"`.                                                                                 |
| `update`     | `code: str`, `rating: float \| int` | `"Đã cập nhật {code}: {old_rating} -> {rating} sao"` (chuỗi `str`)             | - **Bẫy 3 (điểm ngoài [0, 5]):** kiểm tra trước, trả về `"Điểm không hợp lệ: {rating}"`.- **Bẫy 1 (mã viết khác kiểu):** chuẩn hóa trước khi tra cứu; nếu không tồn tại trả về `"Không có shop {code}"`.- **Bẫy 4 (đổi điểm làm đổi hạng):** vẫn trả về `"Đã cập nhật {code}: {old_rating} -> {rating} sao"`, đảm bảo shop không lặp và đúng hạng mới. |
| `top`        | `k: int`                             | `list[str]` gồm `k` dòng đầu bảng, mỗi dòng dạng `"{code} {rating} sao"`. | - `k <= 0`: trả về `[]`.- `k > len(bang)`: trả về toàn bộ bảng.                                                                                                                                                                                                                                                                                                                                                             |
| `rank_of`    | `code: str`                          | `"{code} đứng thứ {rank}/{n}"` (chuỗi `str`, hạng tính từ 1)                 | - **Bẫy 1 (mã viết khác kiểu):** chuẩn hóa trước khi tra cứu.- Không tìm thấy shop: `"Không có shop {code}"`.                                                                                                                                                                                                                                                                                                     |

---

## 2. Thiết kế dữ liệu và hàm so sánh

**Cấu trúc dữ liệu lưu trữ:**

- `self.board: list[tuple[float, str]]` (hoặc `list[list]`): danh sách lưu các cặp `(rating, code)` luôn được duy trì ở trạng thái **đã sắp xếp** theo thứ tự xếp hạng từ cao đến thấp.
- `self.scores: dict[str, float]`: bảng băm ánh xạ `code -> rating` giúp:
  - Kiểm tra `"shop đã có"` (`code in self.scores`) trong thời gian $O(1)$.
  - Lấy điểm cũ của shop nhanh trong thời gian $O(1)$ khi chạy `update`.

*(Nếu cần tối ưu `rank_of` có thể quét `self.board` hoặc dùng thêm chỉ số, nhưng vì đề bài giữ nguyên cấu trúc bảng đã xếp và không dùng `sort`/`sorted`/`insert`, cặp `(self.board, self.scores)` là gọn nhẹ và đạt chuẩn 1.000 shop / 2.000 cập nhật dưới 3 giây dễ dàng.)*

**Hàm so sánh "cặp `a` đứng trước cặp `b`":**

- **Bằng lời:** Cặp `a = (rating_a, code_a)` đứng trước cặp `b = (rating_b, code_b)` nếu điểm đánh giá của `a` **lớn hơn** điểm đánh giá của `b`; nếu hai shop có **cùng điểm**, cặp nào có mã shop **nhỏ hơn** (theo thứ tự so sánh chuỗi / từ điển) sẽ đứng trước.
- **Bằng mã giả:**

```text
FUNCTION comes_before(a, b):
    rating_a, code_a = a
    rating_b, code_b = b
    IF rating_a != rating_b:
        RETURN rating_a > rating_b
    RETURN code_a < code_b
```
