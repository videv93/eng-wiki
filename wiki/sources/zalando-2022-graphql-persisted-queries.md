---
type: "source"
company: "Zalando"
year: 2022
year_note: "Bài đăng 2/2022, theo đường dẫn."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://engineering.zalando.com/posts/2022/02/graphql-persisted-queries-and-schema-stability.html"
tags: "GraphQL, Persisted query, Schema directive, Breaking change"
concepts: ["api-design-va-graphql", "deprecation-va-technical-debt"]
fulltext: true
---
# Tắt GraphQL ở production để dám sửa schema (Zalando, 2022)

**[[zalando]] · 2022 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.zalando.com/posts/2022/02/graphql-persisted-queries-and-schema-stability.html)

> Theo Zalando, 2022.

## Bối cảnh
Zalando có một schema GraphQL chung cho web và app. Đội UI muốn thử nhanh rồi sửa lại. Đội giữ server thì không muốn breaking change một khi schema đã vào nhánh chính. Dùng nhánh riêng cho mỗi tính năng cũng không ổn: mỗi tính năng đụng 3 tới 5 project, trộn nhánh nhanh chóng thành ác mộng.

## Thay đổi chính
**Production không nhận query, chỉ nhận ID.**
1. Developer viết GraphQL như thường.
2. Khi code UI được merge, bước build gửi query lên service GraphQL.
3. Service trả về một ID, là hash của query đã chuẩn hoá.
4. App ở production gửi ID kèm biến.

Vì mọi query đều nằm trong một database, họ biết chính xác field nào đang được dùng. Field không ai dùng thì sửa thoải mái.

**Ba mức ổn định, kiểm lúc đăng ký query:**

| Đánh dấu trên field | Ai dùng được | Sửa được không |
|---|---|---|
| `@draft` | Không ai ở production | Tuỳ ý |
| `@allowedFor` | Chỉ component có tên trong danh sách | Được, chỉ một chỗ phải sửa theo |
| Không đánh dấu | Mọi query | Không, coi như hợp đồng |

Field mới đi từ trên xuống. Nhờ `@draft`, schema chưa xong vẫn merge và deploy được, không cần nhánh riêng.

## Cái giá
Cách này chỉ chặt vì production từ chối mọi query chưa đăng ký. Bài không nêu số liệu, cũng không nói query cũ của app đã cài được giữ bao lâu.

## Bài học cho SWE
- Khi cần biết ai dùng field nào thì bắt đăng ký trước (vì danh sách query đầy đủ hơn việc đoán từ log).
- Khi schema còn thử nghiệm thì ghi độ ổn định ngay trên field (vì merge sớm được mà không ai lỡ dựa vào).

## Liên quan
- [[api-design-va-graphql]] · [[deprecation-va-technical-debt]]
- [[zalando-2021-graphql-ubff]] (phần 1) · [[linkedin-2023-graphql-khong-gateway]]
