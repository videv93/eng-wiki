---
type: "source"
company: "Shopify"
year: 2022
year_note: "Ngày đăng 2022-05-18 (datePublished)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://shopify.engineering/double-entry-transition-tables-shopify"
tags: "Data warehouse, State transition, PySpark, Additive measure"
concepts: ["mo-hinh-hoa-du-lieu", "pipeline-du-lieu-va-analytics"]
fulltext: true
---
# Double entry transition table: đếm state theo thời gian bằng phép cộng (Shopify, 2022)

**[[shopify]] · 2022 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://shopify.engineering/double-entry-transition-tables-shopify)

> Theo Shopify, 2022. "Double entry" ở đây là cách trình bày dữ liệu, không phải sổ kế toán.

## Bối cảnh
Câu hỏi "bao nhiêu merchant đang dùng Shopify Balance, tại từng thời điểm" phụ thuộc hai state độc lập: tài khoản Balance và tài khoản Shopify đều phải active. Team cần theo dõi cả hai cùng lúc.

## Thay đổi chính
Mỗi lần đổi state sinh **hai dòng** thay vì một dòng `from`/`to`: dòng state cũ có `net_change = -1`, dòng state mới có `net_change = +1`. Muốn đếm thì lọc theo state rồi cộng `net_change`; nhóm thêm theo ngày thì ra biến động.

Pipeline PySpark:
1. Mỗi thuộc tính thành một bảng riêng: partition key chung (`account_id`), sort key (`transition_at` cộng `index`) và giá trị.
2. Bước gộp hợp các dòng theo hai key đó, mỗi thuộc tính một cột, chỗ trống lấy giá trị đã biết gần nhất.
3. Bước cuối thêm `net_change` và chèn dòng `-1` cho mỗi lần đổi.

`index` là số thứ tự để phân định hai transition trùng timestamp.

## Vì sao
`net_change` cộng được, nên thêm thuộc tính mới không phải viết lại query cũ. Các thuộc tính nằm chung một bảng, nên nhìn thấy thuộc tính nào làm state tổng đổi.

## Cái giá
Theo Shopify, bản đầu tốn nhiều thời gian và công sức; phần tiết kiệm nằm ở query và bảo trì về sau. Bài không nêu số dòng, chi phí chạy hay cách xử lý event đến muộn.

## Bài học cho SWE
- Khi báo cáo cần đếm entity theo state qua thời gian thì lưu biến động dạng +1/-1 (vì tổng của mọi lát cắt chỉ còn là phép cộng).
- Khi sắp thứ tự theo timestamp thì thêm một tiebreak xác định (vì hai event có thể trùng thời điểm).

## Liên quan
- [[mo-hinh-hoa-du-lieu]] · [[pipeline-du-lieu-va-analytics]]
- [[shopify-2020-type-2-dimensional]] (cách giữ lịch sử theo khoảng thời gian)
