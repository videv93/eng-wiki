---
type: "source"
company: "Neon"
year: 2024
year_note: "Incident ngày 14/8/2024, theo nội dung bài."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://neon.com/blog/incident-review-pageserver-outage-in-us-east-1"
tags: "Pageserver, Control plane, Reconciliation loop, EC2 failure"
concepts: ["su-co-va-postmortem", "failover-va-replica", "tu-dong-hoa-van-hanh"]
fulltext: true
---
# Một máy EC2 chết, 17.037 project chờ script bán tự động (Neon, 2024)

**[[neon]] · 2024 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://neon.com/blog/incident-review-pageserver-outage-in-us-east-1)

> Số liệu là theo Neon, 2024.

## Bối cảnh
Pageserver của Neon giống một cache trên đĩa: dữ liệu bền nằm ở S3, nên mất một pageserver không mất dữ liệu. Nhưng project gắn với nó sẽ đứng khi Postgres cần đọc một trang chưa có trong buffer.

## Điều gì xảy ra
1. 17:28: máy EC2 chết không báo trước.
2. 17:38: alert mới kêu, vì phải chờ mất telemetry vài phút.
3. 17:52: on-call quyết định chuyển 17.037 project sang máy khác. 17:58 bắt đầu chạy script.
4. 18:40: 99,5% đã xong. Khoảng 20 project kẹt vì đang có thao tác dở, phải gỡ tay tới 19:41.

Khoảng 0,4% project trong region bị ảnh hưởng, đa số đứng 30–60 phút.

## Vì sao chậm
Control plane cũ là một queue thao tác, mỗi project chạy một việc một lúc và giả định **mọi việc rồi sẽ xong**. Giả định đó sai khi việc phụ thuộc vào một máy đã chết.

Storage controller mới dùng reconciliation loop: mọi lời gọi tới pageserver đều có thể hỏng, hỏng thì xếp lịch lại. Nó có heartbeat riêng, không chờ hệ alert hay con người, và chuyển việc trong vài giây.

## Cái giá
Bộ mới đã chạy từ 5/2024, nhưng Neon chuyển project lớn trước. Phần lớn project nhỏ vẫn ở hệ cũ khi incident tới. Bù lại, mỗi project đã có sẵn vị trí phụ, nên chuyển xong là cache còn ấm và không có split-brain.

## Bài học cho SWE
- Khi control plane điều khiển máy vật lý thì cho mọi thao tác được phép thất bại và lập kế hoạch lại (vì queue chờ hoàn tất sẽ kẹt ở máy chết).
- Khi đặt mục tiêu phục hồi thì tính cả thời gian phát hiện và quyết định (vì ở đây 30 phút trôi qua trước khi bắt đầu chuyển).

## Liên quan
- [[su-co-va-postmortem]] · [[failover-va-replica]] · [[tu-dong-hoa-van-hanh]]
- [[neon-2026-cai-thien-do-tin-cay]] (hai năm sau)
