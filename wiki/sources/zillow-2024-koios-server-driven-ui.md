---
type: "source"
company: "Zillow"
year: 2024
year_note: "datePublished 2024-04-18 trên zillow.com/news/. Blog zillow.com/tech/ đã chuyển sang zillow.com/news/, site chặn crawler (PerimeterX) và Wayback không có bản đọc được; đọc toàn văn qua trình duyệt 2026-10-21."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.zillow.com/news/koios-a-lightweight-workflow-service-combined-with-server-driven-ui-for-a-better-customer-experience/"
tags: "StreetEasy, Koios, server-driven UI, JSON workflow templates, decision tree, federated GraphQL, Kafka → Snowflake, distributed tracing for funnel, admin UI"
concepts: ["kien-truc-frontend", "event-driven-va-message-queue"]
fulltext: false
read_via: browser
---
# Koios: A lightweight workflow service combined with server-driven UI for a better customer experience

**[[zillow]] · 2024 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://www.zillow.com/news/koios-a-lightweight-workflow-service-combined-with-server-driven-ui-for-a-better-customer-experience/)

## Bối cảnh
- StreetEasy (thương hiệu của Zillow cho New York): mỗi lần muốn hỏi người dùng thêm một câu (lần đầu mua nhà? đã có khoản vay chưa?) là một giải pháp làm riêng trên web và app, mất **vài tháng tới vài quý**; sửa lại thì vướng schema dữ liệu cứng và tích hợp.

## Thay đổi chính
- **Koios**: dịch vụ workflow nhẹ + **server-driven UI**. Luồng nghiệp vụ (cây quyết định: node là hành động, nhánh là kết quả) mô tả bằng **JSON** trên server; client web và mobile vẽ theo đó.
- Sửa câu hỏi hay nhánh chỉ cần deploy template JSON mới, **không deploy web/app**. Template ở nhiều mức (workflow, trang, phần tử) dùng component của design system.
- Nhánh quyết định gọi dữ liệu back-end qua **GraphQL federated**; kích hoạt workflow theo sự kiện realtime của người dùng.
- Kết quả workflow đi qua **Kafka** vào kho **Snowflake**, và qua nền tảng clickstream vào data lake; tiến trình của người dùng trong workflow xem được bằng **distributed tracing** thay vì tích hợp analytics riêng.
- UI admin cho người không viết code tạo bảng hỏi, xem phiên bản và chủ sở hữu. Dự định thêm A/B test nhiều workflow.

## Vì sao
- Đưa logic luồng lên server để vòng lặp sản phẩm không bị khoá vào chu kỳ phát hành app ([[kien-truc-frontend]]); dữ liệu thu được đổ vào hạ tầng event sẵn có ([[event-driven-va-message-queue]]).

## Bài học cho SWE
- Server-driven UI hợp với luồng thay đổi thường xuyên và đồng dạng (bảng hỏi, form), không phải mọi màn hình.
- Tracing có thể làm luôn việc theo dõi funnel nếu mỗi bước là một span.

## Liên quan
- [[zillow-2019-federated-graphql]] · [[zillow-2023-kmm-graphql]] · [[zillow-2024-streeteasy-certified-datasets]]
- [[kien-truc-frontend]] · [[event-driven-va-message-queue]]
