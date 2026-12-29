---
type: "source"
company: "Cloudflare"
year: 2023
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://blog.cloudflare.com/intelligent-automatic-restarts-for-unhealthy-kafka-consumers/"
tags: "Kafka, Health check, Kubernetes, Rebalance"
concepts: ["event-driven-va-message-queue"]
fulltext: true
---
# Liveness check theo tiến độ cho Kafka consumer (Cloudflare, 2023)

**[[cloudflare]] · 2023 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://blog.cloudflare.com/intelligent-automatic-restarts-for-unhealthy-kafka-consumers/)

> Theo Cloudflare, 2023.

## Bối cảnh
Consumer Kafka của Cloudflare chạy trên Kubernetes. Liveness check kinh điển chỉ kiểm kết nối tới broker, nên consumer vẫn "khoẻ" trong khi đứng yên và lag dồn lên. Một kiểu kẹt: khi rebalance, consumer không xác nhận lệnh ngừng và đợi mãi trên partition không còn thuộc về nó; phải restart tay.

## Thay đổi chính
Liveness check đo tiến độ bằng offset của từng partition:
1. Không đọc được offset mới nhất hoặc offset đã commit thì fail.
2. Offset commit bằng offset mới nhất thì pass (không còn việc).
3. Còn việc mà offset commit không đổi so với lần kiểm trước thì fail.

## Incident khi triển khai
Bản đầu gây cascading failure một thời gian sau khi phát hành:
1. Rebalance giao partition khác cho replica.
2. Bộ nhớ còn offset của partition cũ; nó không còn được cập nhật nên bị coi là đứng yên.
3. Liveness fail, pod bị restart, lại gây rebalance.
4. Các replica khác lần lượt rơi vào cùng tình trạng.

Sửa: khi session của thư viện Sarama báo rebalance thì xoá partition đó khỏi map. Họ kiểm bằng cách scale từ một replica lên bằng số partition rồi thu về.

## Vì sao
Kết nối được tới broker không có nghĩa là message đang được xử lý; offset là bằng chứng của tiến độ.

Bài không nêu số liệu về mức giảm incident, chỉ nói giảm đáng kể.

## Bài học cho SWE
- Khi đặt liveness check cho worker thì kiểm tiến độ công việc, không chỉ kết nối (vì worker kẹt vẫn giữ kết nối).
- Khi health check có state thì reset state theo quyền sở hữu partition, và thử riêng ca rebalance (vì restart nhầm tự nuôi chính nó).

## Liên quan
- [[event-driven-va-message-queue]]
- [[cloudflare-2026-scaling-security-scans]]
