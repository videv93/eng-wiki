---
type: "source"
company: "LinkedIn"
year: 2023
year_note: "Trang không ghi ngày; năm theo đường dẫn cũ trên blog kỹ thuật của LinkedIn."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.linkedin.com/blog/engineering/architecture/how-linkedin-adopted-a-graphql-architecture-for-product-developm"
tags: "GraphQL, Rest.li, Query registry, Routing, BFF"
concepts: ["api-design-va-graphql", "api-gateway-va-bff"]
fulltext: true
---
# GraphQL không có gateway: mọi service frontend đều chạy được mọi query (LinkedIn, 2023)

**[[linkedin]] · 2023 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://www.linkedin.com/blog/engineering/architecture/how-linkedin-adopted-a-graphql-architecture-for-product-developm)

> Theo LinkedIn, 2023.

## Bối cảnh
LinkedIn có hàng nghìn microservice Rest.li. Client muốn dựng một màn hình phải tự tìm service, gọi nhiều vòng và xử lý lỗi từng phần. Họ từng viết Deco, một thư viện có ngôn ngữ query riêng. Deco **không có schema**, nên query sai chỉ lộ ở production, và cú pháp khó đọc với hàng trăm kỹ sư frontend.

Lựa chọn là đầu tư tiếp vào Deco hoặc chuyển sang GraphQL. Họ chuyển, và chỉ làm phần đọc, chỉ cho frontend trước.

## Ba quyết định khác số đông
**Schema tự sinh.** Kỹ sư API vẫn viết Rest.li. Máy ghép các schema đó thành một type system GraphQL, kèm bước kiểm tương thích ngược.

**Không có gateway.** Endpoint GraphQL nằm trong từng service frontend, và service nào cũng có cùng schema. Nhờ vậy không thêm một chặng network và không có single point of failure.

**Chỉ chạy query đã đăng ký.** Query được đăng ký lúc release client, production chỉ nhận ID.

## Một request
1. Client gửi ID của query tới `/graphql`.
2. Traffic layer đọc metadata của query, chuyển tới cluster đang giữ dữ liệu của field gốc.
3. Service lấy field gốc bằng lời gọi hàm **trong cùng process**, không serialize.
4. Service gọi các microservice khác cho phần còn lại, có gộp và bỏ trùng.

Không có bước 2 thì cluster nào cũng phải đủ sức cho đỉnh tải của cả hệ.

## Migration
Một layer mỏng trả kết quả của Deco theo định dạng GraphQL. Code client sửa một lần để đọc định dạng mới, rồi từng màn hình đổi sang GraphQL lúc nào cũng được.

## Cái giá
Mỗi query chỉ được có **một** field gốc, vì nhiều field gốc thì không biết chuyển đi đâu. Đưa GraphQL lên ngang performance của Deco là một khó khăn lớn. Bài không nêu số đo.

## Bài học cho SWE
- Khi client do mình viết thì chỉ cho chạy query đã đăng ký (vì vừa chặn query đắt, vừa cache được phần phân tích).
- Khi đổi hai thứ cùng lúc thì đổi định dạng trước, nguồn dữ liệu sau (vì hai hệ chạy song song mà client không cần biết).

## Liên quan
- [[api-design-va-graphql]] · [[api-gateway-va-bff]]
- [[netflix-2020-graphql-federation]] (chọn gateway riêng) · [[linkedin-2023-protobuf-trong-restli]]
