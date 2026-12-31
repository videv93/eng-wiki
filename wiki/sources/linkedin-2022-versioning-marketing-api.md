---
type: "source"
company: "LinkedIn"
year: 2022
year_note: "Trang không ghi ngày; năm theo đường dẫn cũ trên blog LinkedIn và bài InfoQ 8/2022."
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.linkedin.com/blog/engineering/marketing/under-the-hood-how-we-built-api-versioning-for-linkedin-market"
tags: "API versioning, API gateway, Mid-tier, Breaking change"
concepts: ["rpc-va-schema-evolution", "api-gateway-va-bff", "deprecation-va-technical-debt", "api-design-va-graphql"]
fulltext: true
---
# Đổi API gần như hằng tháng, rồi học cách đánh phiên bản (LinkedIn, 2022)

**[[linkedin]] · 2022 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://www.linkedin.com/blog/engineering/marketing/under-the-hood-how-we-built-api-versioning-for-linkedin-market)

> Theo LinkedIn, 2022.

## Bối cảnh
Đối tác dựng công cụ quảng cáo trên Marketing API của LinkedIn. API không có phiên bản, gắn thẳng vào model nội bộ, nên model đổi thì API đổi. Breaking change tới **gần như mỗi tháng**, mỗi cái một hạn ngừng riêng. Đối tác không lập nổi kế hoạch.

## Thay đổi chính
Tách API bên ngoài khỏi service bên trong bằng một mid-tier cho mỗi sản phẩm API. Phía sau, backend không biết gì về phiên bản.

Một request đi qua:
1. **Gateway** xác thực, đọc phiên bản trong header, kiểm phiên bản còn hoạt động.
2. Gateway ánh xạ resource và phiên bản sang đúng class nội bộ, ví dụ `FooResource_v20220101`.
3. Gateway kiểm rate limit và quyền, rồi chuyển tới mid-tier.
4. **Mid-tier** đổi request lên phiên bản mới nhất có thể, qua các transformer do team viết.
5. Mid-tier đổi tiếp sang model nội bộ. Business logic chỉ thấy model này.

## Vì sao đổi lên bản mới nhất trước
Nếu mỗi phiên bản có đường xử lý riêng thì code sẽ nhân bản và khó sửa. Dồn mọi bản về một hình dạng thì chỉ còn một đường. Theo LinkedIn, transformer giảm số nhánh phải giữ cho mỗi schema.

Họ cũng có test tự phát hiện thay đổi ở service phía dưới, để một lần sửa nội bộ không lọt ra ngoài.

## Cái giá
Mỗi phiên bản là một bộ class và transformer phải nuôi. Bài không nêu số liệu nào, kể cả phiên bản được giữ bao lâu.

## Bài học cho SWE
- Khi mở API ra ngoài thì đặt một model riêng giữa nó và model nội bộ (vì nếu không, mỗi lần refactor là một breaking change).
- Khi giữ nhiều phiên bản thì quy đổi về một hình dạng ở rìa (vì logic phân nhánh theo phiên bản sẽ lan khắp code).

## Liên quan
- [[api-design-va-graphql]]
- [[rpc-va-schema-evolution]] · [[api-gateway-va-bff]] · [[deprecation-va-technical-debt]]
- [[stripe-2017-api-versioning]] (đi ngược chiều: đổi response từ mới về cũ)
