---
type: "source"
company: "Shopify"
year: 2020
year_note: "Ngày đăng 2020-08-27 (datePublished)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://shopify.engineering/track-state-type-2-dimensional-models"
tags: "Data warehouse, SCD Type 2, Kafka, PySpark, dbt, Binlog"
concepts: ["mo-hinh-hoa-du-lieu", "pipeline-du-lieu-va-analytics"]
fulltext: true
---
# Type 2 dimensional model: giữ lịch sử của một bảng chỉ biết hiện tại (Shopify, 2020)

**[[shopify]] · 2020 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://shopify.engineering/track-state-type-2-dimensional-models)

> Theo Shopify, 2020.

## Bối cảnh
Bảng `users` của Shopify cập nhật tại chỗ (Type 1), nên không trả lời được "90 ngày trước user dùng ngôn ngữ nào". Team cần câu trả lời đó để đo việc dịch trang admin.

## Thay đổi chính
Model **Type 2** có một dòng cho mỗi khoảng thời gian: `valid_from`, `valid_to`, `is_current`. Ba nguồn lịch sử được cân nhắc:

| Cách | Vì sao không chọn, hoặc chọn |
|---|---|
| Sửa bảng của app để chỉ thêm dòng | Đúng nhất, nhưng migration rủi ro và làm chậm app |
| Ghép các snapshot định kỳ | Mất thay đổi xảy ra giữa hai lần chụp |
| Ghi event vào Kafka mỗi lần record đổi | **Được chọn:** nhanh có, đủ chi tiết |

Dựng model từ event log:
1. Callback `after_commit` của Rails gửi bản ghi mới vào Kafka.
2. Job PySpark bỏ event không đổi cột cần theo dõi và event trùng (Kafka giao at-least-once).
3. Job lấy thời điểm của event kế tiếp làm `valid_to`.

## Vì sao
Bản đầu log **trước khi commit**, nên có event cho thay đổi không bao giờ vào database và model lệch. Chuyển sang `after_commit` mới khớp.

## Cái giá
- Log nằm trong code app: ai đó xoá callback, hoặc một process ghi thẳng database, là mất event.
- Server chết trước khi gửi, hay Kafka sập, cũng mất event. Cách giảm nhẹ: định kỳ so model với state hiện tại rồi bù.
- Delete trông giống update nếu không dùng soft delete hoặc ghi loại event.

Hướng tiếp theo là đọc binlog của MySQL, vì binlog gắn với source of truth và không phụ thuộc code app.

## Bài học cho SWE
- Khi cần lịch sử của bảng cập nhật tại chỗ thì lấy từ log của database nếu có (vì log ở application layer bỏ sót mọi write path khác).
- Khi buộc phải log từ app thì log sau commit và có job so với state hiện tại (vì event có thể mất).

## Liên quan
- [[mo-hinh-hoa-du-lieu]] · [[pipeline-du-lieu-va-analytics]]
- [[airbnb-2017-financial-reporting]] (dùng trigger để giữ lịch sử)
