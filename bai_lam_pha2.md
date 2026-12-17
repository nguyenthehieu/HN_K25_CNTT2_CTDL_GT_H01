# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên:** Nguyễn Thế Hiếu
- **Lớp:** HN-K25-CNTT2
- **Link repository:** https://github.com/nguyenthehieu/HN_K25_CNTT2_CTDL-GT_H01.git
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** Gemini
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:** https://gemini.google.com/app/c3ce545a5f75508a

## 4.6. Khách tiêm rời hàng chờ

> Chấm trực tiếp trên file vaxpoint/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file vaxpoint/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
(Dán kết quả vào đây – xoá dòng này)

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
(Dán toàn bộ kết quả vào đây – xoá dòng này)

```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | | |
| TH2. Hàng chỉ có 1 khách tiêm, khách tiêm đó rời hàng | | |
| TH3. Khách tiêm cuối rời hàng, sau đó thêm 1 khách tiêm mới | | |
| TH4. Mã tiêm chủng không có trong hàng | | |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Trong trường hợp xấu nhất phải duyệt tuần tự qua tối đa $n$ phần tử của hàng chờ nếu node nằm ở cuối hoặc không tồn tại.|
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) |O(1) | Chỉ cần cập nhật lại vài liên kết con trỏ (prev.next) với số thao tác cố định, không phụ thuộc độ dài hàng.|

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không, độ phức tạp thời gian xấu nhất của toàn bộ roi_hang vẫn là $O(n)$ vì bước tìm kiếm theo giá trị vẫn phải duyệt tuyến tính qua các node trong danh sách liên kết đôi. Danh sách liên kết đôi chỉ giúp thao tác gỡ node thuận tiện hơn khi đã có tham chiếu trực tiếp tới node đó (không cần tìm node đứng trước), chứ không rút ngắn được bước tìm kiếm ban đầu.
