---
type: "source"
company: "Harness"
year: 2020
year_note: "`article:published_time` 2020-11-17. Bài viết ở Split; nay nằm trên blog Harness."
stage: "2. Tăng trưởng"
difficulty: "Cơ bản"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.harness.io/blog/complexities-of-building-audit-logs"
tags: "Audit log, Schema, API, Webhook, Retention"
concepts: ["audit-log-va-compliance", "data-retention-va-xoa-du-lieu"]
fulltext: true
---
# Split: audit log đã ghi ra thì gần như không sửa được nữa (Harness, 2020)

**[[harness]] · 2020 · 2. Tăng trưởng · Độ khó: Cơ bản** — [bài gốc](https://www.harness.io/blog/complexities-of-building-audit-logs)

> Theo Split, 2020, công ty làm feature flag nay thuộc blog Harness. Bài không nêu số liệu và không mô tả kho lưu trữ họ dùng.

## Bối cảnh
Audit log ở Split bắt đầu như ở nhiều nơi: một hai khách hỏi, làm nhanh, ít thiết kế. Rồi khách hỏi thêm loại khác, mỗi loại một cấu trúc riêng. Khi mở rộng sang mọi thao tác quản trị, Split làm lại cho thống nhất và thêm webhook.

## Điều khác với dữ liệu thường
- **Không xoá được.** Khách cần giữ nhiều năm, thường từ bảy năm trở lên vì compliance.
- **Khó đổi format.** Hoặc migrate một lượng log rất lớn, hoặc giữ mãi code đọc format cũ.
- **Gần như không đổi được tên loại event.** Nếu `enterprise.create_api_key` thành `api_key.create`, khách đang tìm theo tên cũ sẽ không thấy gì nữa.
- **Nhiều hơn mọi object khác.** Mỗi object có ít nhất một dòng log lúc tạo ra.
- **Đọc theo một kiểu.** Người xem hầu như chỉ cần mới nhất trước, lọc theo khoảng thời gian, và vài trang đầu.

## Cách Split khuyên thiết kế
- Một cấu trúc chung cho mọi loại event. Cấu trúc riêng từng loại làm code rẽ nhánh khắp nơi, và khách không biết tìm việc tạo API key ở mục nào.
- Tính sẵn hai kiểu API: dòng event đẩy ra (webhook) và API tìm kiếm. Khách sớm muộn sẽ cần cả hai.
- Chỉ sort theo thời gian; việc khác dùng filter. Sort tuỳ ý kèm phân trang rất khó trên dữ liệu lớn.
- Hỏi khách có cần log cũ ngay không. Có thể để một hai tháng gần nhất ở kho nhanh, phần còn lại giao sau một giờ.

## Vì sao
Audit log và API đều sống rất lâu, nên API của audit log gần như bất tử. Tác giả từng thấy một công ty mất hơn sáu năm mà chưa bỏ được API v1.

## Cái giá
Thiết kế chung tốn thêm vài tuần lúc đầu, và dùng lại màn hình hay database của tính năng khác thì hấp dẫn hơn. Split cho rằng ở volume lớn thì sự khác biệt mới thành vấn đề.

## Bài học cho SWE
- Khi đặt tên loại event audit đầu tiên thì nghĩ cho cả sản phẩm (vì tên đó không đổi được về sau).
- Khi thiết kế kho audit log thì đi từ cách đọc: mới nhất, lọc theo thời gian (vì đó là gần như toàn bộ nhu cầu).

## Liên quan
- [[audit-log-va-compliance]] · [[data-retention-va-xoa-du-lieu]]
- [[stripe-2017-api-versioning]] (sống chung với hợp đồng API không bỏ được)
