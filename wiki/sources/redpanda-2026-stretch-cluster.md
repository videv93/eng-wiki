---
type: "source"
company: "Redpanda"
year: 2026
year_note: "datePublished Aug 11, 2026 trong metadata trang."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.redpanda.com/blog/multi-region-high-availability-kafka-stretch-clusters"
tags: "Stretch cluster, Raft, Sync replication, Multi-region, RPO = 0, Kubernetes operator, Rolling restart"
concepts: ["failover-va-replica", "do-tin-cay-va-multi-region", "deploy-va-release-an-toan"]
fulltext: true
---
# Multi-region high availability for Kafka workloads with a single Stretch Cluster

**[[redpanda]] · 2026 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.redpanda.com/blog/multi-region-high-availability-kafka-stretch-clusters)

> Bài release note của nhà cung cấp (Redpanda Operator 26.2). Phần lớn là manifest mẫu; wiki chỉ giữ hai ý kiến trúc: stretch cluster và probe cho rolling restart. Mọi nhận định ghi "theo Redpanda". Đọc cùng [[redpanda-2026-shadow-linking]] (bản bất đồng bộ).

## Bối cảnh
- Pipeline dữ liệu quan trọng chạy nhiều gigabit/giây, trải nhiều region. Asynchronous replication (mirroring) luôn để lại cửa sổ mất dữ liệu và cần bước failover.

## Thay đổi chính
- **Stretch Cluster** (GA): **một cluster logic** có broker trải trên nhiều cluster Kubernetes, thường mỗi cluster một AZ, region, thậm chí một cloud. Mỗi partition sao chép bằng **Raft**; ghi chỉ được ack khi đa số replica đã lưu bền.
  - Theo Redpanda: **RPO = 0** (mọi bản ghi đã ack đều nằm trong một quorum trải nhiều miền lỗi) và **RTO = 0** (không có bước failover; các region còn lại vẫn giữ đa số nên tự chạy leader election). Ví dụ trong bài dùng ba pool cho ba region.
  - Hai CRD: `StretchCluster` (cấu hình chung) và `RedpandaBrokerPool` (mỗi cluster thành viên một cái, ghi đè theo region).
- **Probe cho rolling restart:** trước đây operator chỉ xem sức khoẻ toàn cluster, để hở hai cửa:
  - *Trước khi restart:* cluster trông khoẻ nhưng broker sắp restart đang giữ **replica in-sync duy nhất** của một partition; restart là producer `acks=1` có thể mất dữ liệu.
  - *Sau khi restart:* pod báo Ready với Kubernetes trước khi broker bắt kịp replica; restart pod kế tiếp có thể làm mất quorum.
  - Nay: **pre-restart probe** hỏi chính broker có an toàn để restart không (rủi ro mất dữ liệu `acks=1`, partition mất leader, mất quorum với `acks=-1`); **post-restart probe** chờ broker lấy lại đủ replica in-sync (mặc định 100%) mới sang pod sau. Probe lỗi thì **fail closed**: hoãn chứ không đi tiếp.

## Vì sao
- Theo Redpanda: sync qua quorum khác hẳn async: không có cửa sổ mất dữ liệu, không có thao tác promote. (Bài không nói chi phí latency ghi khi quorum trải nhiều region.)
- "Ready" của Kubernetes không biết trạng thái sao chép; chỉ hệ lưu trữ mới biết restart lúc nào là an toàn.

## Bài học cho SWE
- Sync quorum trải nhiều region đổi latency ghi lấy RPO = 0; async đổi ngược lại. Chọn theo dữ liệu nào không được mất ([[failover-va-replica]], [[do-tin-cay-va-multi-region]]).
- Cần ít nhất ba miền lỗi để mất một miền vẫn còn đa số.
- Rolling restart hệ stateful phải hỏi trạng thái replica thật của từng node, không dựa vào health check chung; khi không chắc thì dừng ([[deploy-va-release-an-toan]]).

## Liên quan
- [[redpanda-2026-shadow-linking]] · [[redpanda-2025-su-co-gcp]]
- [[vitess-2026-emergency-reparent]] (quorum và promote ở MySQL)
- [[failover-va-replica]] · [[do-tin-cay-va-multi-region]] · [[deploy-va-release-an-toan]]
