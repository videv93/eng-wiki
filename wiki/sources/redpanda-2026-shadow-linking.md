---
type: "source"
company: "Redpanda"
year: 2026
year_note: "datePublished Apr 21, 2026 trong metadata trang."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.redpanda.com/blog/shadow-linking-disaster-recovery-replication-made-easy"
tags: "Disaster recovery, Async replication, Active-passive, RPO, RTO, Kafka, MirrorMaker, Offset"
concepts: ["failover-va-replica", "do-tin-cay-va-multi-region"]
fulltext: true
---
# Me and my shadow (link!): Disaster recovery replication made easy

**[[redpanda]] · 2026 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.redpanda.com/blog/shadow-linking-disaster-recovery-replication-made-easy)

> Bài của nhà cung cấp giới thiệu tính năng của chính họ (Shadowing, bản enterprise). Mọi nhận định ghi "theo Redpanda". Đọc cùng [[redpanda-2026-stretch-cluster]] (bản sync, RPO = 0).

## Bối cảnh
- DR cho dữ liệu streaming gần như luôn là **sao chép liên tục sang cluster khác**. Hai đại lượng: **RTO** (bao lâu chạy lại được) và **RPO** (mất bao nhiêu dữ liệu, đo bằng thời gian).
- Cách cũ: công cụ ngoài như **MirrorMaker 2** chạy trên một cluster riêng; offset ở cluster đích khác cluster nguồn nên phải **dịch offset**, có thể sinh bản trùng khi link chập chờn.
- Sao chép cũng dùng cho migration nền tảng (backfill rồi giữ sync) và phân phối dữ liệu theo region.

## Thay đổi chính
- **Shadow link** chạy **ngay trong broker** của cluster đích, đọc từ cluster nguồn bằng Kafka API thường; cluster nguồn không biết có link (chỉ thấy thêm tải đọc).
- Sao chép: dữ liệu topic **giữ nguyên offset**, timestamp, header, batch; cấu hình topic; offset đã commit của consumer group; ACL; schema registry (tuỳ chọn).
- Mô hình **active-passive, bất đồng bộ**: producer chỉ được ack khi ghi xong ở cluster nguồn; shadow topic **chỉ đọc** cho tới khi failover, để không lệch nội dung. Failover theo từng topic hoặc cả link; chỉ xoá link khi mọi luồng đã failover.
- **Reciprocal active-passive:** hai cluster, mỗi cluster vừa là nguồn vừa là bóng của cluster kia, đặt tiền tố tên topic theo site (`a_`, `b_`); consumer đọc cả topic local lẫn shadow topic; phải chọn một site chính cho schema registry.
- Số đo của tác giả (2026): nguồn **2,5 GiB/s**, **2,5 triệu message/giây**, lag tổng dưới 10.000 message, tức **RPO hiệu dụng khoảng 4 ms** trung bình.

## Vì sao
- Theo Redpanda: giữ offset thì failover chỉ là trỏ consumer sang cluster mới và đọc tiếp, không dịch offset, không replay sinh trùng.
- Chạy trong broker nên **không cần cluster thứ ba** cho tác vụ sao chép, dùng phần dư của cluster sẵn có.
- Đơn giản làm failover thành việc **diễn tập thường xuyên được**, cho bằng chứng thật về khả năng DR thay vì giả định.

## Bài học cho SWE
- Async replication luôn có cửa sổ mất dữ liệu (RPO > 0); hỏi xem cửa sổ đó đo được và nhỏ cỡ nào ([[failover-va-replica]]).
- Thứ cần sao chép không chỉ là dữ liệu: offset consumer, ACL, schema, cấu hình; thiếu một cái thì failover kẹt.
- Read replica cho tới lúc failover tránh hai bên cùng ghi và lệch nhau.
- Hai region cùng active có thể dựng bằng hai link ngược chiều và quy ước đặt tên ([[do-tin-cay-va-multi-region]]).

## Liên quan
- [[redpanda-2026-stretch-cluster]] (sync Raft giữa region) · [[redpanda-2025-su-co-gcp]]
- [[warpstream-2026-orbit-kafka-migration]] (sao chép giữ offset để migrate Kafka)
- [[failover-va-replica]] · [[do-tin-cay-va-multi-region]]
