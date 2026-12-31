---
type: "source"
company: "LinkedIn"
year: 2026
year_note: "Ngày đăng trên trang: 22/10/2026."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.linkedin.com/blog/engineering/infrastructure/from-membertap-to-backend-how-linkedin-traced-the-member-journey-with-opentelemetry"
tags: "OpenTelemetry, Mobile, ClickHouse, Kafka, Head sampling"
concepts: ["tracing-phan-tan", "kien-truc-frontend"]
fulltext: true
---
# Nối cú chạm của người dùng với database: tracing từ client bằng OpenTelemetry (LinkedIn, 2026)

**[[linkedin]] · 2026 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.linkedin.com/blog/engineering/infrastructure/from-membertap-to-backend-how-linkedin-traced-the-member-journey-with-opentelemetry)

> Số liệu là theo LinkedIn, 2026.

## Bối cảnh
Analytics phía client kể người dùng làm gì, tracing phía server kể hệ thống trả lời ra sao. Hai bên không nối được với nhau, nên muốn lần theo một lỗi người dùng báo thì phải ghép tay.

## Ba ID
Một trace chỉ gói trong một request tới server. Một trang lại bắn nhiều request độc lập. Vì vậy client tạo thêm **pageForestId** khi người dùng vào trang, và gửi nó kèm mọi request cho tới khi rời trang. Mỗi span mang đủ ba ID: trang, trace, span.

## Đường đi của span
1. **Client** gom span thành batch và đổi sang format tracking cũ, để đi nhờ pipeline có sẵn. Làm vậy rẻ và an toàn hơn dựng đường mới.
2. **Frontend** đọc context từ header, mở trace mới và nối ngược về span của client.
3. **Framework HTTP và gRPC chung** tự thêm span cho Java, Python, Go và Rust, service đẩy thẳng vào Kafka.
4. **ClickHouse** nhận cả hai loại, index theo trang, trace rồi thời gian.

## Sampling hai lớp
- **Theo người dùng:** quyết định dựa trên ID thành viên đã ẩn danh, rồi truyền đi khắp stack. Client và server tự quyết riêng thì chỉ có trace cụt. Nhân viên được lấy mẫu nhiều hơn.
- **Theo giá trị của span:** mỗi span khai báo có nuôi metric trải nghiệm hay không. Khoảng 30% span client không quan trọng và được giảm. Phía server họ ước tính cắt được tới 90%.

## Chỗ khó ở client
- **Trang không có điểm kết thúc rõ ràng.** Span gốc được đóng và gửi sớm, thời lượng tính từ span con cuối cùng lúc query.
- **App bị hệ điều hành dừng.** Client cố flush khi xuống nền, nhưng không bảo đảm. Span khởi động app và crash thì gửi ngay, không chờ batch.
- **Dữ liệu cá nhân.** OpenTelemetry để ngỏ phần này, nên họ tự làm allowlist và denylist cho thuộc tính, che dữ liệu, và chỉ giữ trace khoảng một tuần.

## Cái giá
Áp dụng chuẩn mở vẫn phải tự viết wrapper, exporter và bộ sinh ID, nhất là trên web và Android. Bài không nêu tỉ lệ mẫu, overhead trên thiết bị hay thời gian điều tra giảm bao nhiêu.

## Bài học cho SWE
- Khi trace đi qua cả client lẫn server thì chỉ quyết định sampling một lần rồi truyền đi (vì hai quyết định rời nhau cho ra trace dở dang, dễ kết luận sai).
- Khi đo trên mobile thì gửi ngay những span quan trọng nhất (vì app có thể bị dừng trước khi batch kịp đi).

## Liên quan
- [[tracing-phan-tan]] · [[kien-truc-frontend]]
- [[clickhouse-2026-linkedin-tracing-sang-metric]] (kho ClickHouse của cùng hệ) · [[linkedin-2015-real-time-distributed-tracing]] (thế hệ trước, đã có pagekey) · [[meta-2015-android-performance-instrumentation]]
