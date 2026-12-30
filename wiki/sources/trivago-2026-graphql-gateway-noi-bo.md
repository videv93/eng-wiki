---
type: "source"
company: "trivago"
year: 2026
year_note: "Bài đăng 27/3/2026, theo đường dẫn."
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://tech.trivago.com/post/2026-03-27-unifying-internal-apis-a-different-use-case-for-graphql-gateways"
tags: "GraphQL Mesh, Gateway, Schema registry, Audit log, Internal tools"
concepts: ["api-design-va-graphql", "api-gateway-va-bff", "audit-log-va-compliance"]
fulltext: true
---
# Gateway GraphQL cho công cụ nội bộ, nhìn lại sau sáu năm (trivago, 2026)

**[[trivago]] · 2026 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://tech.trivago.com/post/2026-03-27-unifying-internal-apis-a-different-use-case-for-graphql-gateways)

> Theo trivago, 2026.

## Bối cảnh
Công cụ quản trị của trivago nằm rải ở nhiều hệ: cái gọi REST, cái chọc thẳng vào database, cái dựa vào một view phân tích không ai còn hiểu. Năm 2020 họ gom tất cả sau một layer GraphQL cho nhân viên.

Federation bị loại, vì nó đòi mọi team chuyển sang GraphQL và thống nhất schema. Họ dùng GraphQL Mesh, đọc định nghĩa có sẵn (OpenAPI, gRPC, MySQL) rồi tự sinh schema. **Service phía sau không phải sửa gì.** Tới nay có hơn 15 nguồn.

## Chấp nhận graph phẳng
Cùng là khách sạn nhưng có hai type: `DataStorage_Hotel` là dữ liệu thô, `HotelContent_Hotel` là dữ liệu đã xử lý. Họ thôi coi việc không gộp được là thất bại. Người dùng là đồng nghiệp, hiểu dữ liệu. Graph phẳng cũng làm lỗi của một nguồn không lan ra.

## Audit: ghi kết quả, không chỉ ghi ý định
1. Công cụ quản trị gom các mutation, thêm `logAuditEvent` ở cuối, kèm lý do, giá trị cũ và giá trị mong đợi.
2. GraphQL chạy mutation gốc lần lượt, nên bước ghi log luôn chạy sau.
3. Gateway so giá trị trả về với giá trị mong đợi, rồi mới ghi là thành công.
4. Plugin ở gateway bảo đảm mutation quan trọng nào cũng có audit đi kèm.

Cách này hở ở chỗ client khai sai thì log sai, và không dùng được cho cập nhật chạy nền.

## Cái giá
- **Không có schema registry từ đầu.** Team khác đổi API mà không báo. Giờ schema vẫn gửi qua Slack và thêm bằng tay. Đây là điều họ sẽ làm khác nếu bắt đầu lại.
- **Staging không rõ nghĩa.** Các hệ phía sau nối nhau lung tung, nên gateway staging đôi khi phải gọi production.
- Team gateway phải hiểu nghiệp vụ của gần cả công ty.

Đổi lại, việc nối service làm lộ ra field không ai giải thích được và hai team làm trùng nhau.

## Bài học cho SWE
- Khi mình là bên dùng phụ của API người khác thì cần registry báo sớm khi schema đổi (vì họ ưu tiên khách chính, không cố ý bỏ quên mình).
- Khi ghi audit thì so kết quả với mong đợi (vì "đã gọi" không có nghĩa là "đã đổi").

## Liên quan
- [[api-design-va-graphql]] · [[api-gateway-va-bff]] · [[audit-log-va-compliance]]
- [[netflix-2020-graphql-federation]] · [[cloudflare-2025-audit-log-tu-dong]]
