---
type: "source"
company: "LinkedIn"
year: 2025
year_note: "Ngày 3/12/2025 theo trang gốc."
stage: "4. Điều chỉnh"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://www.linkedin.com/blog/engineering/infrastructure/scalable-multi-language-service-discovery-at-linkedin"
tags: "Service discovery, ZooKeeper, Kafka, xDS, Dual read"
concepts: ["service-mesh-va-load-balancing", "migration-khong-downtime", "consensus-va-consistency"]
fulltext: true
---
# Service discovery rời ZooKeeper: chấp nhận cũ vài giây để luôn trả lời được (LinkedIn, 2025)

**[[linkedin]] · 2025 · 4. Điều chỉnh · Độ khó: Nâng cao** — [bài gốc](https://www.linkedin.com/blog/engineering/infrastructure/scalable-multi-language-service-discovery-at-linkedin)

> Số liệu là theo LinkedIn, 2025.

## Bối cảnh
Mười năm liền, mọi app ở LinkedIn ghi địa chỉ của mình thẳng vào ZooKeeper và đọc địa chỉ của nhau từ đó. Hàng trăm nghìn instance nối vào một chỗ.

ZooKeeper giữ thứ tự chặt: đọc, ghi và health check đi chung **một queue**. Khi một app lớn deploy:

1. Địa chỉ của nó đổi liên tục, mọi client đang theo dõi cùng đọc lại.
2. Queue đầy, health check không được xử lý kịp.
3. ZooKeeper coi các session là đã chết và xoá địa chỉ của chúng.
4. Server vẫn sống nhưng không ai tìm thấy, và site mất capacity.

Theo dự phóng, hệ này chạm trần đầu năm 2025. Nó cũng chỉ hỗ trợ tốt Java.

## Thay đổi chính
Tách read path khỏi write path:
- **Ghi:** app gửi địa chỉ và heartbeat vào Kafka.
- **Đọc:** **Observer** viết bằng Go đọc Kafka, giữ mọi thứ trong bộ nhớ, đẩy thay đổi cho client qua stream gRPC theo giao thức xDS.

Dữ liệu này chỉ cần hội tụ, nên họ bỏ strong consistency. Kafka chết thì Observer vẫn trả lời bằng dữ liệu đang có. Một Observer giữ 40.000 stream và gửi 10.000 cập nhật mỗi giây; thiếu thì thêm máy. Dùng xDS nên Envoy và gRPC ở mọi ngôn ngữ đều nói chuyện được.

## Migration cho hàng trăm nghìn host
Bên đọc phải chuyển trước, nhưng chưa ai ghi vào Kafka thì đọc gì? Observer phục vụ **cả hai nguồn**: ưu tiên Kafka, thiếu thì lấy từ ZooKeeper.

- **Dual read:** client vẫn chạy theo ZooKeeper, một thread nền thử với dữ liệu mới và báo chỗ lệch. Lỗi kết nối và bão reconnect được bắt ở bước này.
- **Dual write:** server ghi cả hai nơi, có điểm so độ giống nhau cho từng cluster.
- **Biết lúc nào tắt được:** cron job đọc danh sách ai đang theo dõi trên ZooKeeper. App không ai đọc trong hai tuần thì mới thôi ghi. Danh sách app chặn nhiều nhất cho biết nên thúc ai trước.

## Kết quả
| Thời gian địa chỉ mới tới client | ZooKeeper | Mới |
|---|---|---|
| p50 | dưới 10 giây | dưới 1 giây |
| p99 | dưới 30 giây | dưới 5 giây |

## Cái giá
Các bản Observer có lúc lệch nhau một chút. Config vẫn nằm trong ZooKeeper. Việc này mất nhiều năm.

## Bài học cho SWE
- Khi dữ liệu chỉ cần hội tụ thì đừng để nó phụ thuộc vào strong consistency (vì lúc quá tải, giữ thứ tự sẽ làm mất cả câu trả lời).
- Khi tắt hệ cũ thì đo ai còn đọc nó (vì luôn có client chuyển không theo kế hoạch).

## Liên quan
- [[service-mesh-va-load-balancing]] · [[migration-khong-downtime]] · [[consensus-va-consistency]]
- [[flyio-2022-consul-toan-cau]] (cùng kết luận về consistency) · [[linkedin-2023-graphql-khong-gateway]]
