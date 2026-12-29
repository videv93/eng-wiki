---
type: "source"
company: "Zalando"
year: 2021
year_note: "Tháng 3/2021 theo URL."
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://engineering.zalando.com/posts/2021/03/how-we-use-graphql-at-europes-largest-fashion-e-commerce-company.html"
tags: "GraphQL, BFF, UBFF, Monorepo, Bulkhead, Conway's law"
concepts: ["api-gateway-va-bff", "kien-truc-frontend", "api-design-va-graphql"]
fulltext: true
---
# Zalando gom nhiều BFF về một GraphQL chung (Zalando, 2021)

**[[zalando]] · 2021 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://engineering.zalando.com/posts/2021/03/how-we-use-graphql-at-europes-largest-fashion-e-commerce-company.html)

> Theo Zalando, 2021. Phần 1 của series.

## Bối cảnh
Từ 2015 Zalando dùng BFF: trang chi tiết, wishlist trên web, wishlist trên app đều có một backend riêng. Số BFF tăng thì công việc bị làm lại nhiều lần, xác thực và observability mỗi nơi một kiểu. Tệ nhất là **khách thấy dữ liệu khác nhau**: cùng một logic được viết ở nhiều backend nên app và web lệch nhau (bài minh hoạ bằng ngày giao của cùng một món).

## Thay đổi chính
Từ 2018 Zalando dựng một service GraphQL duy nhất cho mọi frontend, gọi là Unified BFF:
- Một schema chung gồm các entity như `Product`, `Campaign`.
- Một monorepo do hơn 12 team domain cùng sở hữu, theo nguyên tắc đóng góp chung.
- **Không có logic nghiệp vụ trong tầng GraphQL.** Khác biệt giữa web và app do service của team domain quyết định.
- Deploy tách riêng cho web và app, để lỗi bên này không kéo bên kia.

Tới tháng 2/2021, nó phục vụ hơn 80% ca dùng web và 50% ca dùng app.

## Vì sao
Zalando chọn một service thay vì federation nhiều graph, để giữ công cụ, deploy và quản trị ở một chỗ. Khi mọi frontend đọc cùng một entity, hai nền tảng không còn tự tính ra hai kết quả.

## Cái giá
- Service chung thành **god component**: rủi ro kiến trúc được xử lý bằng sở hữu chung, rủi ro vận hành bằng circuit breaker, timeout, retry và tách deploy.
- GraphQL mới với hầu hết mọi người: phải đào tạo hơn 150 developer và tư vấn schema cho từng domain.

Bài không nêu latency, incident hay thời gian build của monorepo.

## Bài học cho SWE
- Khi hai BFF cùng tính một giá trị thì chuyển phép tính xuống service domain (vì BFF sẽ lệch nhau theo thời gian).
- Khi gom nhiều BFF làm một thì cấm logic nghiệp vụ ở đó và tách deploy theo client (vì nếu không, mọi team cùng chịu một lỗi).

## Liên quan
- [[api-design-va-graphql]]
- [[api-gateway-va-bff]] · [[kien-truc-frontend]]
- [[netflix-2020-graphql-federation]] (đi hướng ngược lại, chia graph cho team domain) · [[soundcloud-2021-value-added-services]]
